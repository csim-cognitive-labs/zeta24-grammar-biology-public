"""Replication v2, pre-registered docs/two_entities_replication_v2_protocol_en.md.
Fresh sample disjoint (id + 30% cluster) from pilot 600 and replication
v1 822; cap fixed in advance: <=8 protein chains >=40aa in preferred
assembly and estimated mass <=400 kDa. Same metrics/controls/criteria.
Nothing published."""
import collections, concurrent.futures, gzip, json, os, pickle, random
import numpy as np
import ppi_two_entities_replication as R

BASE = R.BASE
CACHE2 = os.path.join(BASE, "cache_two_entities_replication_v2")
os.makedirs(CACHE2, exist_ok=True)
# mmseqs work dirs go to v2 cache; assembly mmCIF cache shared with v1
R.CACHE = CACHE2
SEED = 20261216
TARGET = 600
MAX_CHAINS = 8
MAX_MASS_DA = 400_000
DA_PER_RES = 110

def process_assembly_v2(pid, asm_id, order):
    """Like R.process_assembly with cap check right after chain building."""
    path = os.path.join(R.ASM_DIR, f"{pid}_assembly{asm_id}.cif.gz")
    if os.path.exists(path):
        with gzip.open(path, "rt", errors="ignore") as fh: text = fh.read()
    else:
        try:
            raw = R.http_get(f"https://files.rcsb.org/download/{pid}-assembly{asm_id}.cif")
        except Exception:
            return "assembly_fetch_failed"
        text = raw.decode(errors="ignore")
        with gzip.open(path, "wt") as fh: fh.write(text)
    chains_d = collections.OrderedDict()
    for a in R.parse_cif_atoms(text):
        if a["atom"] not in ("CA", "CB"): continue
        ch = chains_d.setdefault(a["asym"], dict(entity=a["entity"], res={}))
        d = ch["res"].setdefault(a["seq_id"], dict(aa=R.AA3[a["comp"]]))
        if a["atom"] == "CB" or "coord" not in d:
            d["coord"] = a["xyz"]
    chains = []
    for asym, ch in chains_d.items():
        items = [(k, v) for k, v in sorted(ch["res"].items()) if "coord" in v]
        if len(items) < 40: continue
        chains.append(dict(asym=asym, entity=ch["entity"],
                           seq="".join(v["aa"] for k, v in items),
                           seqnums=np.array([k for k, v in items]),
                           coords=np.array([v["coord"] for k, v in items],
                                           dtype=np.float64)))
    if len(chains) < 2: return "fewer_than_2_chains_ge40"
    if len(chains) > MAX_CHAINS: return "cap_exceeded_chains_gt8"
    if sum(len(c["seq"]) for c in chains) * DA_PER_RES > MAX_MASS_DA:
        return "cap_exceeded_mass_gt400kDa"
    # rest identical to v1: temporarily monkeypatch by delegating degree/pairs
    # (copy of v1 body from degree computation onward)
    from scipy.spatial import cKDTree
    for c in chains:
        n = len(c["seq"])
        if n <= 1200:
            d = np.sqrt(((c["coords"][:, None] - c["coords"][None]) ** 2).sum(-1))
            sep = np.abs(np.arange(n)[:, None] - np.arange(n)[None])
            c["degree"] = ((d < 8) & (sep >= 12)).sum(1)
        else:
            tree = cKDTree(c["coords"])
            neigh = tree.query_ball_point(c["coords"], 8.0)
            deg = np.zeros(n, int)
            for k, nb in enumerate(neigh):
                nb = np.array([m for m in nb if abs(m - k) >= 12], dtype=int)
                if len(nb):
                    dd = np.sqrt(((c["coords"][nb] - c["coords"][k]) ** 2).sum(1))
                    deg[k] = int((dd < 8).sum())
            c["degree"] = deg
    pairs = []
    trees = [cKDTree(c["coords"]) for c in chains]
    for a in range(len(chains)):
        for b in range(a + 1, len(chains)):
            neigh = trees[b].query_ball_point(chains[a]["coords"], 8.0)
            counts = np.array([len(nb) for nb in neigh])
            if counts.sum() < 20: continue
            ii = np.repeat(np.arange(len(chains[a]["seq"])), counts)
            jj = np.concatenate([np.array(nb, dtype=int) for nb in neigh if nb]) \
                if counts.sum() else np.array([], dtype=int)
            d = np.sqrt(((chains[a]["coords"][ii] - chains[b]["coords"][jj]) ** 2).sum(1))
            keep = d < 8.0
            ii, jj = ii[keep], jj[keep]
            if len(ii) < 20: continue
            pairs.append((a, b, chains[a]["seq"] != chains[b]["seq"], ii, jj))
    if not pairs: return "no_pair_ge20_contacts"
    def qualifying(hetero, thresh):
        inter = [np.zeros(len(c["seq"]), bool) for c in chains]
        for a, b, het, ii, jj in pairs:
            if het != hetero or len(ii) < thresh: continue
            inter[a][ii] = True; inter[b][jj] = True
        return [k for k in range(len(chains)) if inter[k].sum() >= 12]
    het30 = qualifying(True, 30); hom30 = qualifying(False, 30)
    if len(het30) < 2 and len(hom30) < 2:
        return "no_qualifying_interface_ge30"
    used = sorted({x for a, b, het, ii, jj in pairs for x in (a, b)})
    remap = {old: new for new, old in enumerate(used)}
    return dict(id=pid, assembly=asm_id, order=order,
                chains=[chains[k] for k in used],
                pairs=[(remap[a], remap[b], het, ii, jj)
                       for a, b, het, ii, jj in pairs],
                hetero30=len(het30) >= 2, homo30=len(hom30) >= 2,
                n_chains_total=len(chains),
                mass_da_est=sum(len(c["seq"]) for c in chains) * DA_PER_RES)

def main():
    os.makedirs(R.ASM_DIR, exist_ok=True)
    funnel = {}
    pilot = json.load(open(os.path.join(BASE, "docs/grammaire_deux_entites_results.json")))
    v1 = json.load(open(os.path.join(BASE, "docs/two_entities_replication_results.json")))
    pilot_ids, v1_ids = pilot["ids"], v1["main"]["ids"]
    funnel.update(pilot_complexes=len(pilot_ids), v1_complexes=len(v1_ids))
    # reference sequences: pilot chains + v1 kept chains
    # pilot_seqs cache lives in v1 cache dir
    R.CACHE = os.path.join(BASE, "cache_two_entities_replication")
    pilot_seqs = R.fetch_pilot_seqs(pilot_ids)
    entity_cache = R.cache_json("entity_seqs.json", {})
    preferred_cache = R.cache_json("preferred.json", {})
    eligible = R.fetch_eligible()
    with open(os.path.join(R.CACHE, "records.pkl"), "rb") as fh:
        v1_state = pickle.load(fh)
    v1_id_set = set(v1_ids)
    v1_kept_seqs = []
    for rec in v1_state["records"]:
        if rec["id"] in v1_id_set and rec["hetero30"]:
            kept, _ = R.kept_chains(rec, True, 30)
            v1_kept_seqs += [rec["chains"][k]["seq"] for k in kept]
    reference_unique = sorted({s for seqs in pilot_seqs.values() for s in seqs}
                              | set(v1_kept_seqs))
    funnel.update(reference_unique_sequences=len(reference_unique),
                  v1_kept_chain_sequences=len(v1_kept_seqs),
                  eligible_xray_res2p5_entities2_4=len(eligible))
    R.CACHE = CACHE2  # mmseqs + new caches here; entity/preferred saved below manually
    pool = [i for i in eligible if i not in set(pilot_ids) and i not in v1_id_set]
    funnel["pool_after_pilot_and_v1_id_exclusion"] = len(pool)
    random.Random(SEED).shuffle(pool)
    order_of = {pid: i for i, pid in enumerate(pool)}
    R.log("reference unique seqs", len(reference_unique), "pool", len(pool))

    state_path = os.path.join(CACHE2, "records_v2.pkl")
    state = {"records": [], "processed": {}, "considered": 0, "wave_funnel": {}}
    if os.path.exists(state_path):
        with open(state_path, "rb") as fh: state = pickle.load(fh)
    records, processed, considered = state["records"], state["processed"], state["considered"]
    wave_funnel = state.get("wave_funnel", {})
    reasons = collections.Counter(processed.values())
    def save_state():
        with open(state_path, "wb") as fh:
            pickle.dump(dict(records=records, processed=processed,
                             considered=considered, wave_funnel=wave_funnel), fh)
        # persist shared entity/preferred caches back to v1 cache dir
        for name, obj in [("entity_seqs.json", entity_cache),
                          ("preferred.json", preferred_cache)]:
            with open(os.path.join(BASE, "cache_two_entities_replication", name), "w") as fh:
                json.dump(obj, fh)
    # fetch_entity_seqs/fetch_preferred save via R.CACHE; point saves to v2 then copy
    selected, sel_info = [], {}
    while considered < len(pool):
        wave = pool[considered:considered + 2000]
        considered += len(wave)
        R.fetch_entity_seqs(wave, entity_cache)
        cand_ids = pool[:considered]
        seqs = list(reference_unique); seq_index = {s: i for i, s in enumerate(seqs)}
        ent_idx = {}
        for pid in cand_ids:
            idxs = []
            for eid, seq in entity_cache.get(pid, []):
                if len(seq) < 40: continue
                if seq not in seq_index:
                    seq_index[seq] = len(seqs); seqs.append(seq)
                idxs.append(seq_index[seq])
            ent_idx[pid] = idxs
        reps = R.cluster_seqs(seqs, "entity_prefilter_v2")
        ref_reps = {reps[i] for i in range(len(reference_unique))}
        survivors, n_excl, n_few = [], 0, 0
        for pid in cand_ids:
            if len(ent_idx[pid]) < 2: n_few += 1; continue
            if any(reps[i] in ref_reps for i in ent_idx[pid]): n_excl += 1; continue
            survivors.append(pid)
        wave_funnel.update(considered_candidates=considered,
                           fewer_than_2_protein_entities_ge40=n_few,
                           excluded_entity_cluster_shared_with_pilot_or_v1=n_excl,
                           entity_prefilter_survivors=len(survivors))
        R.log(f"wave considered={considered} few_ent={n_few} "
              f"entity_cluster_excluded={n_excl} survivors={len(survivors)}")
        todo = [p for p in survivors if p not in processed]
        R.fetch_preferred(todo, preferred_cache)
        todo_asm = []
        for pid in todo:
            if pid not in preferred_cache:
                processed[pid] = "pdbe_summary_failed"; reasons[processed[pid]] += 1
            elif preferred_cache.get(pid) is None:
                processed[pid] = "no_preferred_assembly"; reasons[processed[pid]] += 1
            else:
                todo_asm.append(pid)
        for s in range(0, len(todo_asm), 240):
            batch = todo_asm[s:s + 240]
            with concurrent.futures.ThreadPoolExecutor(12) as ex:
                results = list(ex.map(lambda pid: (pid, process_assembly_v2(
                    pid, preferred_cache[pid], order_of[pid])), batch))
            for pid, res in results:
                if isinstance(res, str):
                    processed[pid] = res
                else:
                    records.append(res)
                    processed[pid] = "hetero30" if res["hetero30"] else "homo30_only"
                reasons[processed[pid]] += 1
            save_state()
            R.log(f"  processed={len(processed)} hetero30="
                  f"{len([r for r in records if r['hetero30']])} reasons={dict(reasons)}")
        hetero_records = [r for r in records if r["hetero30"]]
        selected, sel_info = R.final_selection(hetero_records, reference_unique, hetero=True)
        # final_selection cluster tag writes under R.CACHE (v2) - fine
        R.log("final selection", sel_info)
        if len(selected) >= TARGET:
            break
    funnel.update(wave_funnel)
    funnel["assemblies_processed"] = len(processed)
    funnel["assembly_processing_reasons"] = dict(reasons)
    funnel["hetero30_records_before_final_selection"] = len(
        [r for r in records if r["hetero30"]])
    funnel["final_selection"] = sel_info
    funnel["final_n"] = len(selected)
    funnel["cap"] = dict(max_chains_ge40=MAX_CHAINS, max_mass_da=MAX_MASS_DA,
                         da_per_residue=DA_PER_RES)
    R.log("FUNNEL", json.dumps(funnel, indent=1))

    rng = np.random.default_rng(SEED)
    results = dict(protocol="two_entities_replication_v2_protocol_en.md",
                   seed=SEED, funnel=funnel)
    out_path = os.path.join(BASE, "docs/two_entities_replication_v2_results.json")
    def checkpoint():
        with open(out_path, "w") as fh: json.dump(results, fh, indent=1)
    if len(selected) < 30:
        results["verdict"] = "insufficient_sample"; checkpoint()
        R.log("insufficient sample"); return
    ds = R.build_dataset(selected, hetero=True, thresh=30)
    main_res = R.analyse(ds, "MAIN v2 hetero thresh30 cap8/400kDa", rng, with_controls=True)
    # per-complex unweighted secondary
    junc = R.junction_flags(ds, ds["fam"])
    m1s, m2s = [], []
    for ci in range(len(ds["records"])):
        m = ds["cx_id"] == ci
        if (m & ds["interface"]).sum() and (m & ds["exposed"]).sum():
            m1s.append(junc[m & ds["interface"]].mean() - junc[m & ds["exposed"]].mean())
        cm = ds["ccx"] == ci
        if cm.sum() >= 10:
            ja, jb = junc[ds["ci"][cm]], junc[ds["cj"][cm]]
            m2s.append((ja & jb).mean() - ja.mean() * jb.mean())
    main_res["per_complex_unweighted"] = dict(
        M1_mean=float(np.mean(m1s)), M1_median=float(np.median(m1s)), n_M1=len(m1s),
        M2_mean=float(np.mean(m2s)), M2_median=float(np.median(m2s)), n_M2=len(m2s))
    main_res["chain_counts"] = collections.Counter(
        str(r["n_chains_total"]) for r in selected)
    main_res["max_mass_da_est"] = max(r["mass_da_est"] for r in selected)
    results["main"] = main_res; checkpoint()
    R.log("per-complex M1 mean", main_res["per_complex_unweighted"]["M1_mean"],
          "median", main_res["per_complex_unweighted"]["M1_median"],
          "M2 mean", main_res["per_complex_unweighted"]["M2_mean"])

    R.log("computing SASA sensitivity...")
    sasa_mask, n_with = R.sasa_exposed_mask(ds)
    sasa_m1 = float(junc[ds["interface"]].mean() - junc[sasa_mask].mean())
    sasa_ci, _ = R.bootstrap(ds, junc, rng, exposed_mask=sasa_mask)
    sh = R.sh_flags(ds, ds["fam"])
    results["sensitivity_sasa"] = dict(
        definition="relative SASA >=0.25 isolated chain (Shrake-Rupley, probe 1.4A, 50 points/atom, Tien max ASA), non-interface",
        n_exposed_sasa=int(sasa_mask.sum()), n_residues_with_sasa=n_with,
        exposed_junction_rate=float(junc[sasa_mask].mean()),
        M1_sasa=sasa_m1, M1_sasa_ci95=sasa_ci,
        SH_diff_sasa=float(sh[ds["interface"]].mean() - sh[sasa_mask].mean()))
    R.log(f"SASA exposed {sasa_mask.sum()} M1_sasa {sasa_m1:+.4f} CI {sasa_ci}")
    checkpoint()
    for thresh in (20, 50):
        ds_t = R.build_dataset(selected, hetero=True, thresh=thresh)
        results[f"sensitivity_thresh{thresh}"] = R.analyse(
            ds_t, f"THRESH {thresh}", rng, with_controls=False)
        checkpoint()

    ctrl = [main_res["controls"][k]["M1_mean"] for k in ("permutation", "dwell", "markov")]
    m1_ok = (main_res["M1"] >= 0.015 and main_res["M1_ci95"][0] > 0
             and all(main_res["M1"] >= 3 * c for c in ctrl))
    m2_ok = main_res["M2"] > 0 and main_res["M2_ci95"][0] > 0
    verdict = ("replicated" if m1_ok and m2_ok else
               "M1_replicated_M2_not" if m1_ok else "negative_boundary")
    results["criteria"] = dict(
        M1_ge_0015=bool(main_res["M1"] >= 0.015),
        M1_ci_excludes_0=bool(main_res["M1_ci95"][0] > 0),
        M1_at_least_3x_each_control=bool(all(main_res["M1"] >= 3 * c for c in ctrl)),
        control_M1_means=ctrl,
        ratios=[main_res["M1"] / c if c > 0 else None for c in ctrl],
        M2_positive_ci_excludes_0=bool(m2_ok),
        M4_excess_ge_0015_supporting=bool(main_res["M4_excess"] >= 0.015))
    results["verdict"] = verdict
    results["target_600_reached"] = bool(len(selected) >= TARGET)
    checkpoint()
    R.log("VERDICT", verdict, json.dumps(results["criteria"]))

if __name__ == "__main__":
    main()
