#!/usr/bin/env python3
"""
PSI par tissu, genome-wide — grammaire des transitions aux jonctions d'épissage.

Hypothèse falsifiable : la dynamique de transition côté accepteur (entrée
d'exon) et côté donneur (sortie d'exon), orientée transcription, prédit le
PSI par tissu et sa variabilité inter-tissus au-delà de la composition GC et
des variables canoniques (scores de sites, GT/AG, longueur, tractus
polypyrimidinique, branch-point, ESE/ESS grossiers).

Données publiques sans compte (accès vérifié le 2026-12-13, HTTP 200) :
  - VastDB hg38 PSI_TABLE      https://vastdb.crg.eu/downloads/hg38/PSI_TABLE-hg38.tab.gz
    PSI par groupe d'échantillons + qualité vast-tools (on ne garde que
    OK/SOK en score 1), agrégé ici en 23 tissus adultes (médiane des
    sous-groupes). Cellules, embryon, ESC/iPS exclus de l'agrégation.
  - VastDB hg38 EVENT_INFO     .../EVENT_INFO-hg38.tab.gz (coordonnées, brin)
  - VastDB hg38 SPLICE_SITE_SCORES .../SPLICE_SITE_SCORES-hg38.tab.gz
  - Ensembl GRCh38 release-112, FASTA par chromosome (flancs introniques)
Cache local : .psi_cache/ (ignoré par git). Aucun push GitHub.

Événements : cassette HsaEX, chr1-22+X, longueur 30-500 nt, PSI quantifié
(qualité OK/SOK) dans >= 12 des 23 tissus. Validation : 5 folds à
chromosomes disjoints. Modèles ridge. Contrôles : ablation par bloc de
variables, permutation du bloc dynamique à chromosome constant, bootstrap
par gène du gain. Sortie : docs/psi_tissu_results.json + résumé console.
"""
import collections, gzip, json, math, os, re, statistics, time, urllib.request
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE, ".psi_cache")
os.makedirs(CACHE, exist_ok=True)
CHROMS = [str(i) for i in range(1, 23)] + ["X"]
VAST = "https://vastdb.crg.eu/downloads/hg38/{}-hg38.tab.gz"
UA = {"User-Agent": "Mozilla/5.0"}
T0 = time.time()

# 23 tissus adultes : médiane des sous-groupes VastDB listés (qualité OK/SOK)
TISSUES = {
    "cerveau": ["Cortex", "Cerebellum_a", "Cerebellum_c", "Frontal_Gyrus_old",
                "Frontal_Gyrus_young", "Sup_Temporal_Gyrus", "Whole_Brain_b"],
    "muscle_squelettique": ["Muscle_b", "Muscle_d", "Muscle_e"],
    "coeur": ["Heart_a", "Heart_b", "Heart_c"],
    "foie": ["Liver_a", "Liver_b", "Liver_c"],
    "poumon": ["Lung_b", "Lung_e", "Lung_f"],
    "rein": ["Kidney_d", "Kidney_e", "Kidney_f"],
    "peau": ["Skin_a", "Skin_b", "Skin_c", "Skin_d"],
    "tissu_adipeux": ["Adipose_b", "Adipose_c", "Adipose_d"],
    "sang_WBC": ["WBC_d", "WBC_e"],
    "lymphoide": ["Spleen_a", "Spleen_b", "Lymph_node_b", "Lymph_node_c",
                  "Thymus_a", "Thymus_b"],
    "moelle_osseuse": ["Bone_marrow_a", "Bone_marrow_b", "Bone_marrow_c"],
    "colon": ["Colon_b", "Colon_sigmoid", "Colon_transverse"],
    "intestin_grele": ["Small_intestine"],
    "estomac": ["Stomach_a", "Stomach_b"],
    "pancreas": ["Pancreas_Acinar_Old", "Pancreas_Acinar_Young", "Pancreas_Alpha_Old",
                 "Pancreas_Alpha_Young", "Pancreas_Beta_Old", "Pancreas_Beta_Young",
                 "Pancreas_Duct_Old", "Pancreas_Duct_Young"],
    "prostate": ["Prostate_b", "Prostate_c", "Prostate_d"],
    "ovaire": ["Ovary_a", "Ovary_b"],
    "testis": ["Testis_a", "Testis_b", "Testis_c"],
    "thyroide": ["Thyroid_b", "Thyroid_c", "Thyroid_d"],
    "surrenale": ["Adrenal_b", "Adrenal_c"],
    "vessie": ["Bladder_a"],
    "sein": ["Breast_a", "Breast_Epith_a"],
    "placenta": ["Placenta_a", "Placenta_b", "Placenta_c"],
}
TISSUE_NAMES = list(TISSUES)

def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)

def download(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    log("download", url)
    tmp = path + ".part"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r, \
            open(tmp, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
    os.rename(tmp, path)
    log(" ->", path, os.path.getsize(path) // (1 << 20), "Mo")
    return path

# ---------------------------------------------------------------- événements
def load_events():
    cache = os.path.join(CACHE, "event_info_ex_genome.tsv")
    if os.path.exists(cache):
        rows = []
        for line in open(cache):
            p = line.rstrip("\n").split("\t")
            rows.append(dict(gene=p[0], event=p[1], chrom=p[2], start=int(p[3]),
                             end=int(p[4]), strand=p[5], complex=p[6]))
        log("événements EX genome-wide (cache):", len(rows))
        return rows
    path = download(VAST.format("EVENT_INFO"), os.path.join(CACHE, "EVENT_INFO-hg38.tab.gz"))
    rows, n_tot = [], 0
    with gzip.open(path, "rt", errors="replace") as f:
        header = f.readline().rstrip("\n").split("\t")
        idx = {h: i for i, h in enumerate(header)}
        for line in f:
            n_tot += 1
            p = line.rstrip("\n").split("\t")
            if len(p) <= idx["CO_A"] or not p[idx["EVENT"]].startswith("HsaEX"):
                continue
            m = re.match(r"chr([0-9XY]+):(\d+)-(\d+)$", p[idx["CO_A"]])
            if not m or m.group(1) not in CHROMS:
                continue
            start, end = int(m.group(2)), int(m.group(3))
            if not (30 <= end - start + 1 <= 500):
                continue
            strand = p[idx["REF_CO"]].rsplit(":", 1)[-1]
            if strand not in "+-":
                continue
            rows.append(dict(gene=p[idx["GENE"]], event=p[idx["EVENT"]], chrom=m.group(1),
                             start=start, end=end, strand=strand,
                             complex=p[idx["COMPLEX"]]))
    log(f"EVENT_INFO lignes={n_tot} EX chr1-22+X 30-500nt gardés={len(rows)}")
    with open(cache, "w") as f:
        for r in rows:
            f.write("\t".join([r["gene"], r["event"], r["chrom"], str(r["start"]),
                               str(r["end"]), r["strand"], r["complex"]]) + "\n")
    return rows

# ---------------------------------------------------------------- PSI tissus
def load_psi(events):
    """event -> (psi médian par tissu [23], n sous-groupes quantifiés [23])"""
    cache = os.path.join(CACHE, "psi_tissue_agg.tsv.gz")
    wanted = {e["event"] for e in events}
    if os.path.exists(cache):
        out = {}
        with gzip.open(cache, "rt") as f:
            next(f)
            for line in f:
                p = line.rstrip("\n").split("\t")
                psi = [np.nan if v == "NA" else float(v) for v in p[1:1+len(TISSUE_NAMES)]]
                cnt = [int(v) for v in p[1+len(TISSUE_NAMES):]]
                out[p[0]] = (psi, cnt)
        log("PSI tissus (cache):", len(out), "événements")
        return out
    path = download(VAST.format("PSI_TABLE"), os.path.join(CACHE, "PSI_TABLE-hg38.tab.gz"))
    out, n_tot, n_ex = {}, 0, 0
    with gzip.open(path, "rt", errors="replace") as f:
        header = f.readline().rstrip("\n").split("\t")
        hidx = {h: i for i, h in enumerate(header)}
        # indices (psi, qualité) par tissu
        tissue_cols = []
        for t in TISSUE_NAMES:
            cols = [(hidx[s], hidx[s + "-Q"]) for s in TISSUES[t] if s in hidx]
            missing = [s for s in TISSUES[t] if s not in hidx]
            if missing:
                log("ATTENTION sous-groupes absents de PSI_TABLE:", t, missing)
            tissue_cols.append(cols)
        for line in f:
            n_tot += 1
            p = line.rstrip("\n").split("\t")
            if len(p) < 6 or p[1] not in wanted:
                continue
            n_ex += 1
            psi_row, cnt_row = [], []
            for cols in tissue_cols:
                vals = []
                for ip, iq in cols:
                    v = p[ip]
                    if v == "NA":
                        continue
                    q1 = p[iq].split(",", 1)[0]
                    if q1 in ("OK", "SOK"):
                        vals.append(float(v) / 100.0)
                psi_row.append(float(np.median(vals)) if vals else np.nan)
                cnt_row.append(len(vals))
            out[p[1]] = (psi_row, cnt_row)
    log(f"PSI_TABLE lignes={n_tot} EX retenus={n_ex} agrégés={len(out)}")
    with gzip.open(cache, "wt") as f:
        f.write("event\t" + "\t".join(TISSUE_NAMES) + "\t" +
                "\t".join(t + "_n" for t in TISSUE_NAMES) + "\n")
        for ev, (psi, cnt) in out.items():
            f.write(ev + "\t" + "\t".join("NA" if math.isnan(v) else f"{v:.4f}" for v in psi) +
                    "\t" + "\t".join(str(c) for c in cnt) + "\n")
    return out

def load_scores():
    path = download(VAST.format("SPLICE_SITE_SCORES"),
                    os.path.join(CACHE, "SPLICE_SITE_SCORES-hg38.tab.gz"))
    out = {}
    with gzip.open(path, "rt", errors="replace") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) != 3 or not p[0].startswith("HsaEX"):
                continue
            d = out.setdefault(p[0], {})
            if len(p[1]) == 23:
                d["acc"] = float(p[2])
            elif len(p[1]) == 9:
                d["don"] = float(p[2])
    log("scores de sites EX:", len(out),
        "complets:", sum(1 for v in out.values() if len(v) == 2))
    return out

def load_genome(chrom):
    path = os.path.join(CACHE, f"chr{chrom}.fa.gz")
    if not os.path.exists(path):
        url = (f"https://ftp.ensembl.org/pub/release-112/fasta/homo_sapiens/dna/"
               f"Homo_sapiens.GRCh38.dna.chromosome.{chrom}.fa.gz")
        download(url, path)
    with gzip.open(path, "rb") as f:
        f.readline()
        seq = f.read().replace(b"\n", b"").upper()
    return seq

# ---------------------------------------------------------------- variables
COMP = bytes.maketrans(b"ACGTN", b"TGCAN")
def rc_b(s): return s.translate(COMP)[::-1]
def gc(s): return (s.count("G") + s.count("C")) / max(1, len(s))

ESE = ["GAAGAA", "AAGAGG", "GGAGGA", "GAAGAG", "AAGGAG", "GGAGAA"]
ESS = ["TAGGG", "GTAGGG", "GGGAGG", "TTAGGG"]
MOTIFS = {  # motifs RBP (ADN), densités positionnelles amont/exon/aval
    "RBFOX": ["TGCATG"],
    "MBNL_YGCY": ["TGCT", "TGCC", "CGCT", "CGCC"],
    "PTBP_pyr": ["TCTCT", "CTCTC", "TTTCT", "TCTTT"],
    "QKI": ["ACTAAC", "ACTAAT"],
    "CELF_UGUG": ["TGTGT", "TGTATG"],
    "NOVA_YCAY": ["TCAT", "TCAC", "CCAT", "CCAC"],
    "hnRNP_Grich": ["TAGGG", "GGGAGG"],
}
ENCODINGS = {"HS": "GC", "RY": "AG", "KM": "GT"}  # fort/faible, purine, céto

def junction_dyn(before, after):
    """before/after >=50 nt orientés transcription (after/before exon tronqué si court).
    Fenêtre ±25 pour la dynamique pure ; échelles 10/25/50 pour le régime GC."""
    win = before[-25:] + after[:25]
    out = {}
    for enc, cls in ENCODINGS.items():
        st = [c in cls for c in win]
        trans = sum(a != b for a, b in zip(st, st[1:])) / (len(st) - 1)
        alt = sum(st[i] != st[i+1] and st[i+1] != st[i+2]
                  for i in range(len(st) - 2)) / (len(st) - 2)
        runs, cur, n = [], st[0], 1
        for x in st[1:]:
            if x == cur: n += 1
            else: runs.append(n); cur, n = x, 1
        runs.append(n)
        out[f"trans_{enc}"] = trans
        out[f"alt_{enc}"] = alt
        out[f"dwell_{enc}"] = statistics.mean(runs)
    di = collections.Counter(win[i:i+2] for i in range(len(win) - 1))
    tot = sum(di.values())
    out["ent_di"] = -sum((v/tot) * math.log2(v/tot) for v in di.values())
    out["cpg_rate"] = di.get("CG", 0) / tot
    out["tpa_rate"] = di.get("TA", 0) / tot
    for k in (10, 25, 50):
        b, a = before[-k:], after[:k]
        out[f"signed_gc{k}"] = gc(a) - gc(b)
        out[f"abs_gc{k}"] = abs(gc(a) - gc(b))
    pur = lambda s: sum(c in "AG" for c in s) / max(1, len(s))
    out["signed_pur25"] = pur(after[:25]) - pur(before[-25:])
    bins = [gc(before[-50:-25]), gc(before[-25:]), gc(after[:25]), gc(after[25:50])]
    out["gc_gradient"] = ((bins[2] + bins[3]) - (bins[0] + bins[1])) / 2
    out["gc_jump25"] = bins[2] - bins[1]
    return out

# noms de variables, par bloc
DYN_PURE_KEYS = ([f"{k}_{e}" for e in ENCODINGS for k in ("trans", "alt", "dwell")] +
                 ["ent_di", "cpg_rate", "tpa_rate"])
DYN_REGIME_KEYS = ([f"{k}_gc{s}" for s in (10, 25, 50) for k in ("signed", "abs")] +
                   ["signed_pur25", "gc_gradient", "gc_jump25"])
BASE_FEATS = ["gc_exon", "gc_intron_up", "gc_intron_down",
              "score_acc", "score_don", "log_len", "ppt", "ppt_yrun",
              "branchpoint", "ese", "ess", "is_AG_acc", "is_GT_don"]
ACC_PURE = ["acc_" + k for k in DYN_PURE_KEYS]
DON_PURE = ["don_" + k for k in DYN_PURE_KEYS]
ACC_REG = ["acc_" + k for k in DYN_REGIME_KEYS]
DON_REG = ["don_" + k for k in DYN_REGIME_KEYS]
MOTIF_FEATS = [f"motif_{m}_{z}" for m in MOTIFS for z in ("up", "exon", "down")]
ALL_FEATS = BASE_FEATS + ACC_PURE + DON_PURE + ACC_REG + DON_REG + MOTIF_FEATS
FIDX = {f: i for i, f in enumerate(ALL_FEATS)}

def build_dataset(events, psi_map, scores):
    """Retient >=12 tissus quantifiés ; retourne meta, X, Y (tissus), funnel."""
    kept, funnel = [], collections.Counter()
    for e in events:
        if e["event"] not in psi_map:
            funnel["sans ligne PSI_TABLE"] += 1
            continue
        psi, cnt = psi_map[e["event"]]
        n_t = sum(1 for v in psi if not math.isnan(v))
        if n_t < 12:
            funnel["<12 tissus quantifiés OK/SOK"] += 1
            continue
        kept.append((e, psi, cnt, n_t))
    log("retenus >=12 tissus:", len(kept), "rejets:", dict(funnel))
    by_chrom = collections.defaultdict(list)
    for i, (e, *_ ) in enumerate(kept):
        by_chrom[e["chrom"]].append(i)
    X = np.full((len(kept), len(ALL_FEATS)), np.nan)
    ag = gt = 0
    for chrom in CHROMS:
        idxs = by_chrom.get(chrom, [])
        if not idxs:
            continue
        seq = load_genome(chrom)
        log(f"chr{chrom}: {len(idxs)} événements, génome {len(seq)/1e6:.0f} Mb")
        for i in idxs:
            e, psi, cnt, n_t = kept[i]
            s, en = e["start"] - 1, e["end"]  # 0-based, end exclusif
            exon_g, up_g, down_g = seq[s:en], seq[s-50:s], seq[en:en+50]
            if e["strand"] == "+":
                exon_b, intron_up_b, intron_down_b = exon_g, up_g, down_g
            else:
                exon_b = rc_b(exon_g); intron_up_b = rc_b(down_g); intron_down_b = rc_b(up_g)
            exon = exon_b.decode(); iu = intron_up_b.decode(); idn = intron_down_b.decode()
            length = len(exon)
            sc = scores.get(e["event"], {})
            ppt_zone = iu[-40:-5]
            feats = {
                "gc_exon": gc(exon), "gc_intron_up": gc(iu), "gc_intron_down": gc(idn),
                "score_acc": sc.get("acc", np.nan), "score_don": sc.get("don", np.nan),
                "log_len": math.log10(length),
                "ppt": sum(c in "CT" for c in ppt_zone) / max(1, len(ppt_zone)),
                "ppt_yrun": max((len(m.group(0)) for m in re.finditer(r"[CT]+", ppt_zone)), default=0),
                "branchpoint": len(re.findall(r"[CT][ACGT][CT][AG]A[CT]", iu[-50:-15])),
                "ese": sum(exon.count(m) for m in ESE) / length * 100,
                "ess": sum(exon.count(m) for m in ESS) / length * 100,
                "is_AG_acc": float(iu[-2:] == "AG"),
                "is_GT_don": float(idn[:2] == "GT"),
            }
            ag += feats["is_AG_acc"]; gt += feats["is_GT_don"]
            for k, v in junction_dyn(iu, exon).items():
                feats["acc_" + k] = v
            for k, v in junction_dyn(exon, idn).items():
                feats["don_" + k] = v
            for m, pats in MOTIFS.items():
                for z, zone in (("up", iu), ("exon", exon), ("down", idn)):
                    feats[f"motif_{m}_{z}"] = (sum(zone.count(p) for p in pats)
                                               / max(1, len(zone)) * 100)
            for k, v in feats.items():
                X[i, FIDX[k]] = v
        del seq
    meta = [dict(gene=e["gene"], event=e["event"], chrom=e["chrom"], strand=e["strand"],
                 complex=e["complex"], length=e["end"]-e["start"]+1, n_tissues=n_t)
            for e, psi, cnt, n_t in kept]
    Y = np.array([psi for e, psi, cnt, n_t in kept], float)
    log(f"canonique: AG accepteur {ag/len(kept):.3f}  GT donneur {gt/len(kept):.3f}")
    return meta, X, Y, dict(funnel)

# ---------------------------------------------------------------- modèles
FOLDS = [["1", "6", "11", "16", "21"], ["2", "7", "12", "17", "22"],
         ["3", "8", "13", "18", "X"], ["4", "9", "14", "19"], ["5", "10", "15", "20"]]

def ridge_oof(X, Y, chroms, feat_idx, lam=10.0, X_override=None):
    """Prédictions hors échantillon, folds à chromosomes disjoints.
    Y : (n,) ou (n,k) sans NaN. Retourne pred même forme."""
    Xuse = X if X_override is None else X_override
    Y2 = Y.reshape(len(Y), -1)
    pred = np.full(Y2.shape, np.nan)
    chroms = np.asarray(chroms)
    for fold in FOLDS:
        te = np.isin(chroms, fold); tr = ~te
        Xtr = Xuse[np.ix_(tr, feat_idx)].astype(float).copy()
        Xte = Xuse[np.ix_(te, feat_idx)].astype(float).copy()
        med = np.nanmedian(Xtr, axis=0)
        for A in (Xtr, Xte):
            ii = np.where(~np.isfinite(A)); A[ii] = np.take(med, ii[1])
        mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-9
        Xtr = np.c_[np.ones(tr.sum()), (Xtr - mu) / sd]
        Xte = np.c_[np.ones(te.sum()), (Xte - mu) / sd]
        A = Xtr.T @ Xtr + lam * np.diag([0] + [1] * len(feat_idx))
        W = np.linalg.solve(A, Xtr.T @ Y2[tr])
        pred[te] = Xte @ W
    return pred.reshape(Y.shape)

def r2(y, p):
    m = np.isfinite(y) & np.isfinite(p)
    return float(1 - np.sum((y[m]-p[m])**2) / np.sum((y[m]-y[m].mean())**2))

def auc_score(y_bin, score):
    """AUC de rang (Mann-Whitney, ex æquo moyennés)."""
    order = np.argsort(score, kind="mergesort")
    ranks = np.empty(len(score), float)
    s = score[order]
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j+1] == s[i]:
            j += 1
        ranks[order[i:j+1]] = (i + j) / 2 + 1
        i = j + 1
    pos = y_bin == 1; npos, nneg = pos.sum(), (~pos).sum()
    return float((ranks[pos].sum() - npos*(npos+1)/2) / (npos*nneg))

def spearman(x, y):
    m = np.isfinite(x) & np.isfinite(y)
    rx = np.argsort(np.argsort(x[m])); ry = np.argsort(np.argsort(y[m]))
    return float(np.corrcoef(rx, ry)[0, 1])

def gene_bootstrap_gain(y, p_base, p_full, genes, n_rep=500, seed=0):
    """IC95 du gain R², rééchantillonnage par gène (agrégats par gène)."""
    ug, inv = np.unique(np.asarray(genes), return_inverse=True)
    agg = np.zeros((len(ug), 5))  # n, sum y, sum y2, sse base, sse full
    np.add.at(agg[:, 0], inv, 1)
    np.add.at(agg[:, 1], inv, y)
    np.add.at(agg[:, 2], inv, y**2)
    np.add.at(agg[:, 3], inv, (y-p_base)**2)
    np.add.at(agg[:, 4], inv, (y-p_full)**2)
    rng = np.random.default_rng(seed)
    gains = []
    for _ in range(n_rep):
        sel = rng.integers(0, len(ug), len(ug))
        a = agg[sel].sum(0)
        sst = a[2] - a[1]**2 / a[0]
        gains.append((a[3] - a[4]) / sst)
    return [float(np.percentile(gains, 2.5)), float(np.percentile(gains, 97.5))]

def main():
    events = load_events()
    psi_map = load_psi(events)
    scores = load_scores()
    cache_npz = os.path.join(CACHE, "psi_tissue_dataset.npz")
    cache_meta = os.path.join(CACHE, "psi_tissue_meta.json")
    if os.path.exists(cache_npz) and os.path.exists(cache_meta):
        d = np.load(cache_npz); X, Y = d["X"], d["Y"]
        meta = json.load(open(cache_meta)); funnel = {}
        log("dataset (cache):", X.shape)
    else:
        meta, X, Y, funnel = build_dataset(events, psi_map, scores)
        np.savez_compressed(cache_npz, X=X, Y=Y)
        json.dump(meta, open(cache_meta, "w"))
    n = len(meta)
    chroms = [m["chrom"] for m in meta]; genes = [m["gene"] for m in meta]
    with np.errstate(all="ignore"):
        y_mean = np.nanmean(Y, axis=1); y_sd = np.nanstd(Y, axis=1)
        y_iqr = np.nanpercentile(Y, 75, axis=1) - np.nanpercentile(Y, 25, axis=1)
        y_range = np.nanmax(Y, axis=1) - np.nanmin(Y, axis=1)
    complete = np.isfinite(Y).all(axis=1)
    regulated = (y_sd >= 0.10) & (y_mean > 0.05) & (y_mean < 0.95)
    simple = np.array([m["complex"] == "S" for m in meta])
    log(f"n={n} gènes={len(set(genes))} complets 23 tissus={complete.sum()} "
        f"régulés(sd>=0.10)={regulated.sum()} complexes S={simple.sum()}")
    log("par chromosome:", dict(sorted(collections.Counter(chroms).items(),
                                       key=lambda kv: CHROMS.index(kv[0]))))
    log("PSI moyen: moy %.3f méd %.3f | sd inter-tissus moy %.3f méd %.3f" %
        (y_mean.mean(), np.median(y_mean), y_sd.mean(), np.median(y_sd)))
    for j, t in enumerate(TISSUE_NAMES):
        col = Y[:, j]
        log(f" tissu {t:20s} quantifié={np.isfinite(col).sum():6d} "
            f"PSI méd={np.nanmedian(col):.3f}")

    def idx(feats): return [FIDX[f] for f in feats]
    dyn_pure = ACC_PURE + DON_PURE
    dyn_all = dyn_pure + ACC_REG + DON_REG
    models = {
        "base_GC_canonique": BASE_FEATS,
        "dyn_pure_seule": dyn_pure,
        "base+dyn_pure": BASE_FEATS + dyn_pure,
        "base+dyn_pure+regime": BASE_FEATS + dyn_all,
        "base+dyn+motifs_RBP": BASE_FEATS + dyn_all + MOTIF_FEATS,
        "base+accepteur_seul": BASE_FEATS + ACC_PURE + ACC_REG,
        "base+donneur_seul": BASE_FEATS + DON_PURE + DON_REG,
        "base+motifs_RBP_seuls": BASE_FEATS + MOTIF_FEATS,
    }
    targets = {"psi_moyen": y_mean, "sd_intertissus": y_sd,
               "iqr_intertissus": y_iqr, "range_intertissus": y_range}
    results = {"n": n, "n_genes": len(set(genes)), "n_complete": int(complete.sum()),
               "n_regulated": int(regulated.sum()), "n_simple_S": int(simple.sum()),
               "funnel_rejets": funnel,
               "par_chromosome": dict(collections.Counter(chroms)),
               "tissus": TISSUES, "modeles": {}, "par_tissu": {},
               "sensibilites": {}, "permutation": {}, "bootstrap": {}, "auc": {}}
    preds = {}
    Yt = np.column_stack(list(targets.values()))
    for name, feats in models.items():
        P = ridge_oof(X, Yt, chroms, idx(feats))
        preds[name] = P
        results["modeles"][name] = {t: {"r2": r2(Yt[:, j], P[:, j]),
                                        "spearman": spearman(Yt[:, j], P[:, j])}
                                    for j, t in enumerate(targets)}
        log(name, {t: round(results["modeles"][name][t]["r2"], 4) for t in targets})

    # gains par fold (chromosomes tenus à l'écart) pour psi_moyen et sd
    for tname in ("psi_moyen", "sd_intertissus"):
        j = list(targets).index(tname)
        gains = []
        for fold in FOLDS:
            te = np.isin(np.asarray(chroms), fold)
            gains.append({"fold_chroms": fold, "n": int(te.sum()),
                          "gain_dyn_pure": r2(Yt[te, j], preds["base+dyn_pure"][te, j])
                                           - r2(Yt[te, j], preds["base_GC_canonique"][te, j]),
                          "gain_dyn_complete": r2(Yt[te, j], preds["base+dyn_pure+regime"][te, j])
                                               - r2(Yt[te, j], preds["base_GC_canonique"][te, j])})
        results.setdefault("gains_par_fold", {})[tname] = gains
        log("gains par fold", tname,
            [round(g["gain_dyn_complete"], 4) for g in gains])

    # bootstrap par gène du gain (psi moyen, sd)
    for tname in ("psi_moyen", "sd_intertissus"):
        j = list(targets).index(tname)
        for model in ("base+dyn_pure", "base+dyn_pure+regime", "base+dyn+motifs_RBP"):
            ci = gene_bootstrap_gain(Yt[:, j], preds["base_GC_canonique"][:, j],
                                     preds[model][:, j], genes)
            gain = results["modeles"][model][tname]["r2"] - \
                results["modeles"]["base_GC_canonique"][tname]["r2"]
            results["bootstrap"].setdefault(tname, {})[model] = {"gain": gain, "ic95": ci}
            log("bootstrap", tname, model, "gain %.4f IC95 [%.4f; %.4f]" % (gain, *ci))

    # par tissu : cas complets 23 tissus, prédiction multi-sortie
    Xc, Yc = X[complete], Y[complete]
    chroms_c = [c for c, k in zip(chroms, complete) if k]
    tissue_preds = {}
    for name in ("base_GC_canonique", "base+dyn_pure", "base+dyn_pure+regime",
                 "base+dyn+motifs_RBP", "base+accepteur_seul", "base+donneur_seul"):
        tissue_preds[name] = ridge_oof(Xc, Yc, chroms_c, idx(models[name]))
    for j, t in enumerate(TISSUE_NAMES):
        row = {name: r2(Yc[:, j], tissue_preds[name][:, j]) for name in tissue_preds}
        row["gain_dyn_pure"] = row["base+dyn_pure"] - row["base_GC_canonique"]
        row["gain_dyn_complete"] = row["base+dyn_pure+regime"] - row["base_GC_canonique"]
        row["gain_motifs"] = row["base+dyn+motifs_RBP"] - row["base+dyn_pure+regime"]
        row["psi_median"] = float(np.median(Yc[:, j]))
        results["par_tissu"][t] = row
        log(f"tissu {t:20s} R2 base={row['base_GC_canonique']:.4f} "
            f"+dyn={row['base+dyn_pure+regime']:.4f} gain={row['gain_dyn_complete']:+.4f} "
            f"acc={row['base+accepteur_seul']-row['base_GC_canonique']:+.4f} "
            f"don={row['base+donneur_seul']-row['base_GC_canonique']:+.4f}")
    gains_t = [results["par_tissu"][t]["gain_dyn_complete"] for t in TISSUE_NAMES]
    results["par_tissu_resume"] = {
        "gain_median": float(np.median(gains_t)), "gain_min": float(min(gains_t)),
        "gain_max": float(max(gains_t)),
        "n_tissus_gain_positif": int(sum(g > 0 for g in gains_t)), "n_tissus": len(gains_t)}

    # sensibilités : régulés, S pur (réévaluation des prédictions OOF sur sous-ensemble)
    for label, mask in (("regules_sd>=0.10", regulated), ("complexe_S_pur", simple),
                        ("complets_23_tissus", complete)):
        sub = {}
        for name in ("base_GC_canonique", "base+dyn_pure", "base+dyn_pure+regime",
                     "base+dyn+motifs_RBP"):
            sub[name] = {t: r2(Yt[mask, j], preds[name][mask, j])
                         for j, t in enumerate(targets)}
        sub["n"] = int(mask.sum())
        results["sensibilites"][label] = sub
        log("sensibilité", label, "n", sub["n"],
            {k: round(v["psi_moyen"], 4) for k, v in sub.items() if isinstance(v, dict)})

    # distribution du PSI (audit : bimodalité constitutif / rarement inclus)
    results["distribution_psi_moyen"] = {
        f"{lo}-{hi}": int(((y_mean >= lo) & (y_mean < hi)).sum())
        for lo, hi in [(0, .05), (.05, .1), (.1, .3), (.3, .7), (.7, .9), (.9, .95), (.95, 1.01)]}
    results["sd_quantiles"] = {str(q): float(np.quantile(y_sd, q))
                               for q in (0.5, 0.9, 0.95, 0.99)}
    jb, jf = TISSUE_NAMES.index("cerveau"), TISSUE_NAMES.index("foie")
    mb = np.isfinite(Y[:, jb]) & np.isfinite(Y[:, jf])
    results["corr_psi_cerveau_foie"] = float(np.corrcoef(Y[mb, jb], Y[mb, jf])[0, 1])
    log("distribution PSI moyen", results["distribution_psi_moyen"],
        "corr cerveau-foie %.3f" % results["corr_psi_cerveau_foie"])

    # sous-ensembles réentraînés (sélection sur la cible : population différente,
    # à lire comme sensibilité, pas comme estimation principale)
    results["sous_ensembles_reentraines"] = {}
    for label, mask in (("intermediaires_0.1-0.9", (y_mean > 0.1) & (y_mean < 0.9)),
                        ("variables_sd>=0.05", y_sd >= 0.05),
                        ("variables_sd>=0.10", y_sd >= 0.10)):
        sub = {"n": int(mask.sum())}
        ch_sub = [c for c, k in zip(chroms, mask) if k]
        for name in ("base_GC_canonique", "base+dyn_pure", "base+dyn_pure+regime",
                     "base+dyn+motifs_RBP"):
            P = ridge_oof(X[mask], Yt[mask], ch_sub, idx(models[name]))
            sub[name] = {t: r2(Yt[mask, j], P[:, j]) for j, t in enumerate(targets)}
        results["sous_ensembles_reentraines"][label] = sub
        log("réentraîné", label, "n", sub["n"],
            {k: round(v["psi_moyen"], 4) for k, v in sub.items() if isinstance(v, dict)},
            "| sd:", {k: round(v["sd_intertissus"], 4)
                      for k, v in sub.items() if isinstance(v, dict)})

    # contrastes tissu-spécifiques directs (cas complets) : delta PSI entre tissus
    results["contrastes_tissus"] = {}
    pairs = [("cerveau", "sang_WBC"), ("cerveau", "foie"),
             ("muscle_squelettique", "foie"), ("muscle_squelettique", "cerveau"),
             ("testis", "sang_WBC"), ("foie", "sang_WBC")]
    D = np.column_stack([Yc[:, TISSUE_NAMES.index(a)] - Yc[:, TISSUE_NAMES.index(b)]
                         for a, b in pairs])
    for name in ("base_GC_canonique", "base+dyn_pure", "base+dyn_pure+regime",
                 "base+dyn+motifs_RBP"):
        P = ridge_oof(Xc, D, chroms_c, idx(models[name]))
        for j, (a, b) in enumerate(pairs):
            results["contrastes_tissus"].setdefault(f"{a}-{b}", {})[name] = r2(D[:, j], P[:, j])
    for j, (a, b) in enumerate(pairs):
        row = results["contrastes_tissus"][f"{a}-{b}"]
        row["sd_delta"] = float(D[:, j].std())
        row["gain_dyn"] = row["base+dyn_pure+regime"] - row["base_GC_canonique"]
        log(f"contraste {a}-{b}: sd={row['sd_delta']:.3f} R2 base="
            f"{row['base_GC_canonique']:.4f} +dyn={row['base+dyn_pure+regime']:.4f} "
            f"gain={row['gain_dyn']:+.4f}")

    # AUC inclusion haute (>0,8) vs basse (<0,2), score = prédiction OOF
    for tname, y in (("psi_moyen", y_mean),
                     ("cerveau", Y[:, TISSUE_NAMES.index("cerveau")]),
                     ("muscle_squelettique", Y[:, TISSUE_NAMES.index("muscle_squelettique")]),
                     ("foie", Y[:, TISSUE_NAMES.index("foie")]),
                     ("sang_WBC", Y[:, TISSUE_NAMES.index("sang_WBC")])):
        mask = np.isfinite(y) & ((y > 0.8) | (y < 0.2))
        yb = (y[mask] > 0.8).astype(int)
        # prédictions du modèle psi_moyen réutilisées comme score pour les tissus :
        # on refait proprement par tissu sur cas quantifiés du tissu
        row = {"n": int(mask.sum()), "n_haut": int(yb.sum())}
        for name in ("base_GC_canonique", "base+dyn_pure+regime", "base+dyn+motifs_RBP"):
            if tname == "psi_moyen":
                score = preds[name][mask, 0]
            else:
                m2 = np.isfinite(y)
                p_all = np.full(n, np.nan)
                p_all[m2] = ridge_oof(X[m2], y[m2], [c for c, k in zip(chroms, m2) if k],
                                      idx(models[name]))
                score = p_all[mask]
            row[name] = auc_score(yb, score)
        results["auc"][tname] = row
        log("AUC", tname, {k: (round(v, 4) if isinstance(v, float) else v)
                           for k, v in row.items()})

    # permutation : bloc dynamique permuté entre événements du même chromosome
    rng = np.random.default_rng(1)
    dyn_idx = idx(dyn_all)
    perm_gains = {"psi_moyen": [], "sd_intertissus": []}
    chrom_arr = np.asarray(chroms)
    for rep in range(20):
        Xp = X.copy()
        for c in CHROMS:
            ii = np.where(chrom_arr == c)[0]
            Xp[np.ix_(ii, dyn_idx)] = X[np.ix_(rng.permutation(ii), dyn_idx)]
        P = ridge_oof(X, Yt[:, :2], chroms, idx(models["base+dyn_pure+regime"]),
                      X_override=Xp)
        for j, tname in enumerate(("psi_moyen", "sd_intertissus")):
            perm_gains[tname].append(
                r2(Yt[:, j], P[:, j]) - results["modeles"]["base_GC_canonique"][tname]["r2"])
        log(f"permutation {rep+1}/20 gains",
            [round(perm_gains[t][-1], 4) for t in perm_gains])
    for tname, g in perm_gains.items():
        results["permutation"][tname] = {
            "gains": g, "moyenne": float(np.mean(g)), "max": float(max(g)),
            "gain_observe": results["modeles"]["base+dyn_pure+regime"][tname]["r2"]
                            - results["modeles"]["base_GC_canonique"][tname]["r2"]}

    # corrélations simples avec psi moyen et sd (variables clés)
    results["correlations"] = {}
    for f in ["gc_exon", "gc_intron_up", "gc_intron_down", "score_acc", "score_don",
              "acc_trans_HS", "don_trans_HS", "acc_trans_RY", "don_trans_RY",
              "acc_abs_gc25", "don_abs_gc25", "acc_signed_gc25", "don_signed_gc25",
              "acc_ent_di", "don_ent_di"]:
        col = X[:, FIDX[f]]
        results["correlations"][f] = {"psi_moyen": spearman(col, y_mean),
                                      "sd_intertissus": spearman(col, y_sd)}
    out = os.path.join(BASE, "docs", "psi_tissu_results.json")
    json.dump(results, open(out, "w"), indent=1, ensure_ascii=False)
    log("résultats écrits:", out)
    print(json.dumps(results["par_tissu_resume"], indent=1))

if __name__ == "__main__":
    main()
