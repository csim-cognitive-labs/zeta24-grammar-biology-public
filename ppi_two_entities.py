"""Pilote A grammaire deux entites : interfaces proteine-proteine PDB.

PDBe PDB unite asymetrique, heterocomplexes, interface >=30 contacts, X-ray <=2.5A, 2-4 entites proteiques.
Metriques pre-enregistrees docs/grammaire_deux_entites.md (M1-M4),
controles permutation/dwell/Markov, paires aleatoires, bootstrap
par complexe, predicteur groupe par complexe.
"""
import json, collections, random, urllib.request, concurrent.futures, hashlib
import numpy as np

BASE = "/home/hatch/workspace/grammar-biology-pilot"
N_TARGET = 600
AA3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E",
       "GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F",
       "PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V","MSE":"M",
       "SEC":"C","PYL":"K"}
FAM = {}
for aa in "AILMFVWY": FAM[aa] = 0   # H
for aa in "STNQKRHDEC": FAM[aa] = 1 # S
for aa in "GP": FAM[aa] = 2         # B
CHARGE = {aa: (1 if aa in "KRH" else -1 if aa in "DE" else 0)
          for aa in "ACDEFGHIKLMNPQRSTVWY"}

def post_json(url, payload):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())

def fetch_ids():
    nodes = [
        ("exptl.method", "exact_match", "X-RAY DIFFRACTION"),
        ("rcsb_entry_info.resolution_combined", "less_or_equal", 2.5),
        ("rcsb_entry_info.polymer_entity_count_protein", "range",
         {"from": 2, "to": 4, "include_lower": True, "include_upper": True}),
        ("rcsb_entry_info.molecular_weight", "less_or_equal", 400),
    ]
    query = {"query": {"type": "group", "logical_operator": "and", "nodes": [
        {"type": "terminal", "service": "text", "parameters": {
            "attribute": a, "operator": o, "value": v}} for a, o, v in nodes]},
        "return_type": "entry",
        "request_options": {"paginate": {"start": 0, "rows": 10000},
                            "results_content_type": ["experimental"]}}
    res = post_json("https://search.rcsb.org/rcsbsearch/v2/query", query)
    ids = [x["identifier"] for x in res["result_set"]]
    print("eligibles", res["total_count"], "recuperes", len(ids), flush=True)
    random.Random(20261214).shuffle(ids)
    return ids

def parse_pdb(text):
    chains = collections.defaultdict(dict)
    for line in text.splitlines():
        if line.startswith("ENDMDL"):
            break
        if not line.startswith("ATOM"):
            continue
        atom = line[12:16].strip()
        if atom not in ("CA", "CB"):
            continue
        resname = line[17:20].strip()
        if resname not in AA3:
            continue
        if line[16] not in (" ", "A"):
            continue
        chain = line[21]
        key = (int(line[22:26]), line[26])
        d = chains[chain].setdefault(key, {"aa": AA3[resname]})
        xyz = np.array([float(line[30:38]), float(line[38:46]),
                        float(line[46:54])])
        if atom == "CB" or "coord" not in d:
            d["coord"] = xyz
    out = []
    for chain, residues in chains.items():
        items = [(k, v) for k, v in sorted(residues.items()) if "coord" in v]
        if len(items) < 40:
            continue
        out.append(dict(chain=chain,
                        seq="".join(v["aa"] for k, v in items),
                        seqnums=np.array([k[0] for k, v in items]),
                        coords=np.array([v["coord"] for k, v in items])))
    return out if len(out) >= 2 else None

def fetch_complex(pdb_id):
    try:
        url = f"https://www.ebi.ac.uk/pdbe/entry-files/download/pdb{pdb_id.lower()}.ent"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            text = r.read().decode(errors="ignore")
    except Exception:
        return None
    chains = parse_pdb(text)
    if not chains:
        return None
    for c in chains:
        d = np.sqrt(((c["coords"][:, None] - c["coords"][None]) ** 2).sum(-1))
        sep = np.abs(np.arange(len(c["seq"]))[:, None] -
                     np.arange(len(c["seq"]))[None])
        c["degree"] = ((d < 8) & (sep >= 12)).sum(1)
        c["interface"] = np.zeros(len(c["seq"]), bool)
    contacts = []
    for a in range(len(chains)):
        for b in range(a + 1, len(chains)):
            if chains[a]["seq"] == chains[b]["seq"]:
                continue  # heterocomplexes seulement
            ca, cb = chains[a], chains[b]
            d = np.sqrt(((ca["coords"][:, None] - cb["coords"][None]) ** 2).sum(-1))
            ii, jj = np.where(d < 8)
            if len(ii) < 30:
                continue  # interface large, anti empilement cristallin
            for i, j in zip(ii.tolist(), jj.tolist()):
                contacts.append((a, i, b, j))
                ca["interface"][i] = True; cb["interface"][j] = True
    if len(contacts) < 30:
        return None
    if sum(c["interface"].sum() >= 12 for c in chains) < 2:
        return None
    # ne garder que chaines participant a une interface
    keep = [k for k, c in enumerate(chains) if c["interface"].sum() >= 12]
    remap = {old: new for new, old in enumerate(keep)}
    chains = [chains[k] for k in keep]
    contacts = [(remap[a], i, remap[b], j) for a, i, b, j in contacts
                if a in remap and b in remap]
    return dict(id=pdb_id, chains=chains, contacts=contacts)

def junction_flags(fam, chain_id, consec_prev, consec_next):
    j = np.zeros(len(fam), bool)
    j[1:] |= consec_prev[1:] & (fam[1:] != fam[:-1])
    j[:-1] |= consec_next[:-1] & (fam[:-1] != fam[1:])
    return j

def main():
    ids = fetch_ids()
    complexes, seen, tried = [], set(), 0
    with concurrent.futures.ThreadPoolExecutor(12) as ex:
        for start in range(0, len(ids), 240):
            batch = ids[start:start + 240]; tried += len(batch)
            for res in ex.map(fetch_complex, batch):
                if res is None:
                    continue
                key = hashlib.md5("|".join(sorted(
                    c["seq"] for c in res["chains"])).encode()).hexdigest()
                if key in seen:
                    continue
                seen.add(key); complexes.append(res)
                if len(complexes) >= N_TARGET:
                    break
            print("tried", tried, "kept", len(complexes), flush=True)
            if len(complexes) >= N_TARGET:
                break
    print("complexes", len(complexes))

    # tableaux globaux
    fam_l, chg_l, chain_l, cx_l, int_l, exp_l, seq_l = [], [], [], [], [], [], []
    contacts_g, profiles = [], []
    chain_slices = []
    offset = 0; chain_counter = 0
    per_cx = []
    for ci, cx in enumerate(complexes):
        starts = []
        for c in cx["chains"]:
            n = len(c["seq"]); starts.append(offset)
            fam_l += [FAM[a] for a in c["seq"]]
            chg_l += [CHARGE[a] for a in c["seq"]]
            seq_l += list(c["seq"])
            chain_l += [chain_counter] * n; cx_l += [ci] * n
            int_l += c["interface"].tolist()
            exp_l += ((c["degree"] <= 2) & ~c["interface"]).tolist()
            chain_slices.append((offset, offset + n, c["seqnums"]))
            offset += n; chain_counter += 1
        for a, i, b, j in cx["contacts"]:
            contacts_g.append((starts[a] + i, starts[b] + j, ci))
        # profils transitions interface par paire de chaines
        pair_contacts = collections.Counter((a, b) for a, i, b, j in cx["contacts"])
        for (a, b), nc in pair_contacts.items():
            if nc < 10:
                continue
            profs = []
            for ch in (a, b):
                c = cx["chains"][ch]
                pos = np.where(c["interface"])[0]
                near = np.zeros(len(c["seq"]), bool)
                for p in pos:
                    near[max(0, p - 5):p + 6] = True
                f = np.array([FAM[x] for x in c["seq"]])
                tr = np.zeros(9)
                ok = near[:-1] & near[1:] & (np.diff(c["seqnums"]) == 1)
                for x, y in zip(f[:-1][ok], f[1:][ok]):
                    tr[x * 3 + y] += 1
                profs.append(tr / max(tr.sum(), 1))
            profiles.append((profs[0], profs[1], ci))
    fam = np.array(fam_l); chg = np.array(chg_l); chain_id = np.array(chain_l)
    cx_id = np.array(cx_l); interface = np.array(int_l); exposed = np.array(exp_l)
    consec_prev = np.zeros(len(fam), bool); consec_next = np.zeros(len(fam), bool)
    for s, e, seqnums in chain_slices:
        d = np.diff(seqnums) == 1
        consec_prev[s + 1:e] = d; consec_next[s:e - 1] = d
    ci_arr = np.array([c[0] for c in contacts_g]); cj_arr = np.array([c[1] for c in contacts_g])
    ccx = np.array([c[2] for c in contacts_g])

    def metrics(f):
        j = junction_flags(f, chain_id, consec_prev, consec_next)
        m1 = j[interface].mean() - j[exposed].mean()
        ja, jb = j[ci_arr], j[cj_arr]
        m2 = (ja & jb).mean() - ja.mean() * jb.mean()
        return m1, m2, j

    m1, m2, junc = metrics(fam)
    print(f"M1 {m1:.4f} interface_junc {junc[interface].mean():.4f} "
          f"exposed_junc {junc[exposed].mean():.4f} n_int {interface.sum()} n_exp {exposed.sum()}")
    print(f"M2 {m2:.4f} both {(junc[ci_arr]&junc[cj_arr]).mean():.4f} "
          f"marg {junc[ci_arr].mean():.4f} {junc[cj_arr].mean():.4f} contacts {len(ci_arr)}")

    # jonction S<->H stricte
    def sh_flags(f):
        s = np.zeros(len(f), bool)
        pair = ((f[:-1] == 0) & (f[1:] == 1)) | ((f[:-1] == 1) & (f[1:] == 0))
        pair &= consec_next[:-1]
        s[:-1] |= pair; s[1:] |= pair
        return s
    sh = sh_flags(fam)
    print(f"SH interface {sh[interface].mean():.4f} exposed {sh[exposed].mean():.4f} "
          f"diff {sh[interface].mean()-sh[exposed].mean():.4f}")

    # composition interface vs expose
    for name, mask in [("interface", interface), ("exposed", exposed)]:
        print(name, {k: round(float((fam[mask] == v).mean()), 4)
                      for k, v in [("H", 0), ("S", 1), ("B", 2)]})

    # M3 complementarite
    fa, fb = fam[ci_arr], fam[cj_arr]
    for x in range(3):
        for y in range(3):
            obs = ((fa == x) & (fb == y)).mean()
            exp = (fa == x).mean() * (fb == y).mean()
            print(f"M3 fam {x}-{y} obs {obs:.4f} exp {exp:.4f} ratio {obs/max(exp,1e-9):.3f}")
    ca, cb_ = chg[ci_arr], chg[cj_arr]
    both_charged = (ca != 0) & (cb_ != 0)
    print(f"charges: paires chargees {both_charged.mean():.4f} "
          f"opposees parmi chargees {(ca[both_charged]*cb_[both_charged]<0).mean():.4f}")

    # M4 profils
    rng = np.random.default_rng(7)
    def corr(a, b):
        if a.std() == 0 or b.std() == 0: return 0.0
        return float(np.corrcoef(a, b)[0, 1])
    real = np.array([corr(a, b) for a, b, _ in profiles])
    lefts = [a for a, b, _ in profiles]; rights = [b for a, b, _ in profiles]
    rand_corrs = []
    for _ in range(200):
        perm = rng.permutation(len(rights))
        rand_corrs.append(np.mean([corr(lefts[i], rights[perm[i]])
                                   for i in range(len(lefts)) if perm[i] != i]))
    print(f"M4 paires {len(profiles)} corr reelle moy {real.mean():.4f} "
          f"med {np.median(real):.4f} aleatoire moy {np.mean(rand_corrs):.4f} "
          f"sd {np.std(rand_corrs):.4f}")

    # controles sequence
    def permuted():
        f = fam.copy()
        for s, e, _ in chain_slices:
            f[s:e] = rng.permutation(f[s:e])
        return f
    def run_shuffled():
        f = fam.copy()
        for s, e, _ in chain_slices:
            seg = fam[s:e]; runs = []
            start = 0
            for k in range(1, len(seg) + 1):
                if k == len(seg) or seg[k] != seg[start]:
                    runs.append(seg[start:k]); start = k
            order = rng.permutation(len(runs))
            f[s:e] = np.concatenate([runs[k] for k in order])
        return f
    def markov():
        f = fam.copy()
        for s, e, _ in chain_slices:
            seg = fam[s:e]
            trans = np.ones((3, 3))
            for x, y in zip(seg[:-1], seg[1:]):
                trans[x, y] += 1
            trans /= trans.sum(1, keepdims=True)
            out = np.empty(len(seg), int); out[0] = seg[0]
            for k in range(1, len(seg)):
                out[k] = rng.choice(3, p=trans[out[k - 1]])
            f[s:e] = out
        return f
    controls = {}
    for name, gen in [("permutation", permuted), ("dwell", run_shuffled),
                      ("markov", markov)]:
        vals = [metrics(gen())[:2] for _ in range(50)]
        arr = np.array(vals); controls[name] = arr
        print(f"controle {name}: M1 moy {arr[:,0].mean():.4f} sd {arr[:,0].std():.4f} "
              f"max {arr[:,0].max():.4f} | M2 moy {arr[:,1].mean():.4f} "
              f"sd {arr[:,1].std():.4f} max {arr[:,1].max():.4f}", flush=True)

    # bootstrap par complexe M1 M2
    n_cx = len(complexes)
    agg = np.zeros((n_cx, 8))
    for ci in range(n_cx):
        m = cx_id == ci
        agg[ci, 0] = (junc & interface & m).sum(); agg[ci, 1] = (interface & m).sum()
        agg[ci, 2] = (junc & exposed & m).sum(); agg[ci, 3] = (exposed & m).sum()
        cm = ccx == ci
        agg[ci, 4] = (junc[ci_arr] & junc[cj_arr] & cm).sum()
        agg[ci, 5] = (junc[ci_arr] & cm).sum(); agg[ci, 6] = (junc[cj_arr] & cm).sum()
        agg[ci, 7] = cm.sum()
    boots = []
    for _ in range(1000):
        sel = rng.integers(0, n_cx, n_cx); a = agg[sel].sum(0)
        boots.append([a[0]/a[1] - a[2]/a[3], a[4]/a[7] - (a[5]/a[7])*(a[6]/a[7])])
    boots = np.array(boots)
    print(f"bootstrap M1 IC95 [{np.percentile(boots[:,0],2.5):.4f};{np.percentile(boots[:,0],97.5):.4f}] "
          f"M2 IC95 [{np.percentile(boots[:,1],2.5):.4f};{np.percentile(boots[:,1],97.5):.4f}]")

    # predicteur interface vs expose, groupe par complexe
    mask = interface | exposed
    y = interface[mask].astype(float); groups = cx_id[mask]
    idxs = np.where(mask)[0]
    # features
    def features(with_grammar):
        cols = []
        for v in range(3): cols.append((fam[idxs] == v).astype(float))
        cols.append((chg[idxs] > 0).astype(float)); cols.append((chg[idxs] < 0).astype(float))
        # composition locale +-5
        for v in range(3):
            loc = np.zeros(len(idxs))
            for k, i in enumerate(idxs):
                s = max(0, i - 5); e = min(len(fam), i + 6)
                same = chain_id[s:e] == chain_id[i]
                loc[k] = (fam[s:e][same] == v).mean()
            cols.append(loc)
        if with_grammar:
            prev_f = np.where(consec_prev[idxs], fam[np.maximum(idxs - 1, 0)], 3)
            next_f = np.where(consec_next[idxs], fam[np.minimum(idxs + 1, len(fam) - 1)], 3)
            for v in range(4): cols.append((prev_f == v).astype(float))
            for v in range(4): cols.append((next_f == v).astype(float))
            cols.append(junc[idxs].astype(float)); cols.append(sh[idxs].astype(float))
        return np.column_stack(cols)
    def auc(ytrue, score):
        order = np.argsort(score); ranks = np.empty(len(score), float)
        ranks[order] = np.arange(1, len(score) + 1)
        # ties approx ignore (scores continus)
        pos = ytrue == 1
        return float((ranks[pos].sum() - pos.sum() * (pos.sum() + 1) / 2) /
                     (pos.sum() * (~pos).sum()))
    def cv_auc(X):
        fold_of_cx = {c: hash(str(c)) % 5 for c in range(n_cx)}
        folds = np.array([fold_of_cx[g] for g in groups])
        scores = np.zeros(len(y))
        for fold in range(5):
            tr, te = folds != fold, folds == fold
            mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-9
            Xtr = np.column_stack([np.ones(tr.sum()), (X[tr] - mu) / sd])
            Xte = np.column_stack([np.ones(te.sum()), (X[te] - mu) / sd])
            w = np.zeros(Xtr.shape[1])
            for _ in range(300):
                p = 1 / (1 + np.exp(-Xtr @ w))
                grad = Xtr.T @ (p - y[tr]) / tr.sum() + 1e-4 * w
                w -= 0.5 * grad
            scores[te] = Xte @ w
        return auc(y, scores)
    auc_comp = cv_auc(features(False)); auc_gram = cv_auc(features(True))
    print(f"AUC composition {auc_comp:.4f} composition+grammaire {auc_gram:.4f} "
          f"gain {auc_gram-auc_comp:+.4f} n {len(y)} positifs {int(y.sum())}")

    results = dict(n_complexes=n_cx, n_residues=int(len(fam)),
                   n_interface=int(interface.sum()), n_exposed=int(exposed.sum()),
                   n_contacts=int(len(ci_arr)), M1=float(m1), M2=float(m2),
                   interface_junc=float(junc[interface].mean()),
                   exposed_junc=float(junc[exposed].mean()),
                   sh_diff=float(sh[interface].mean() - sh[exposed].mean()),
                   M4_real=float(real.mean()), M4_random=float(np.mean(rand_corrs)),
                   M4_pairs=len(profiles),
                   controls={k: dict(M1_mean=float(v[:, 0].mean()), M1_sd=float(v[:, 0].std()),
                                     M2_mean=float(v[:, 1].mean()), M2_sd=float(v[:, 1].std()))
                             for k, v in controls.items()},
                   boot_M1=[float(np.percentile(boots[:, 0], 2.5)),
                            float(np.percentile(boots[:, 0], 97.5))],
                   boot_M2=[float(np.percentile(boots[:, 1], 2.5)),
                            float(np.percentile(boots[:, 1], 97.5))],
                   auc_composition=auc_comp, auc_grammar=auc_gram,
                   ids=[c["id"] for c in complexes])
    with open(f"{BASE}/docs/grammaire_deux_entites_results.json", "w") as fh:
        json.dump(results, fh, indent=1)
    print("saved")

if __name__ == "__main__":
    main()
