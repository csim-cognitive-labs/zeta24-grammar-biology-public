"""Titration point break / plafond (Charles 2026-12-14).

Degrader progressivement l'ordre : fraction p des positions choisie
au hasard, familles permutees entre positions choisies, composition
exactement constante. p = 0..1 par pas de 0,05, 20 repetitions.
Proteines : metrique jonction 0,292 (replication 1991, donnees locales).
Premiers : crible 20M, ecarts normalises, correlation lag-1 et
alternance conditionnelle (duree suivante selon tercile courant).
Interfaces : si results json present, retelecharger les complexes
retenus et titrer M1/M2 de la meme facon (10 repetitions).
Ajustements : lineaire, quadratique (1-p)^2, sigmoide logistique,
rupture piecewise (point break libre). AIC compare.
"""
import json, collections
import numpy as np

BASE = "/home/hatch/workspace/grammar-biology-pilot"
rng = np.random.default_rng(20261214)
PS = np.arange(0, 1.0001, 0.05)

def degrade(fam, p, rng):
    if p == 0: return fam
    out = fam.copy()
    sel = rng.random(len(fam)) < p
    if sel.sum() > 1:
        out[sel] = rng.permutation(out[sel])
    return out

def fit_models(ps, ys):
    """Retourne dict modele -> (AIC, params, prediction)."""
    n = len(ps); out = {}
    def aic(resid, k):
        rss = max((resid ** 2).sum(), 1e-18)
        return n * np.log(rss / n) + 2 * k
    # lineaire y=a+b p
    A = np.column_stack([np.ones(n), ps]); coef, *_ = np.linalg.lstsq(A, ys, rcond=None)
    out["lineaire"] = (aic(ys - A @ coef, 2), coef.tolist())
    # quadratique libre
    A = np.column_stack([np.ones(n), ps, ps ** 2]); coef, *_ = np.linalg.lstsq(A, ys, rcond=None)
    out["quadratique"] = (aic(ys - A @ coef, 3), coef.tolist())
    # plafond (1-p)^2 * a
    x = (1 - ps) ** 2; a = (x @ ys) / (x @ x)
    out["(1-p)^2"] = (aic(ys - a * x, 1), [float(a)])
    # sigmoide a/(1+exp((p-p0)/s)) grille
    best = None
    for p0 in np.arange(0.05, 0.96, 0.01):
        for s in [0.02, 0.05, 0.08, 0.12, 0.2, 0.35]:
            x = 1 / (1 + np.exp((ps - p0) / s)); a = (x @ ys) / (x @ x)
            val = aic(ys - a * x, 3)
            if best is None or val < best[0]: best = (val, [float(a), float(p0), s])
    out["sigmoide"] = best
    # rupture piecewise : a avant break, lineaire apres vers 0 en p=1
    best = None
    for bp in np.arange(0.05, 0.96, 0.01):
        x = np.where(ps <= bp, 1.0, (1 - ps) / (1 - bp))
        a = (x @ ys) / (x @ x); val = aic(ys - a * x, 2)
        if best is None or val < best[0]: best = (val, [float(a), float(bp)])
    out["rupture"] = best
    return out

def report_curve(name, curves):
    curves = np.array(curves)  # reps x ps
    mean, sd = curves.mean(0), curves.std(0)
    print(f"\n{name} base {mean[0]:.4f}")
    for p, m, s in zip(PS, mean, sd):
        print(f"  p={p:.2f} {m:.4f} +- {s:.4f}  ratio {m/mean[0] if mean[0]!=0 else 0:.3f}")
    models = fit_models(PS, mean)
    for k, (a, params) in sorted(models.items(), key=lambda kv: kv[1][0]):
        print(f"  modele {k}: AIC {a:.1f} params {[round(x,4) for x in params]}")
    # seuil pratique : premier p ou ratio < 0.5, < 0.1
    ratio = mean / mean[0] if mean[0] != 0 else mean
    for thr in (0.5, 0.1):
        below = PS[ratio < thr]
        print(f"  ratio < {thr} des p = {below[0]:.2f}" if len(below) else f"  ratio jamais < {thr}")
    return dict(mean=mean.tolist(), sd=sd.tolist(),
                models={k: dict(aic=float(a), params=params) for k, (a, params) in models.items()})

results = {}

# --- Proteines jonction ---
rows = json.load(open(f"{BASE}/results_replication.json"))
by = collections.defaultdict(list)
for r in rows: by[r['acc']].append(r)
data = {}
for acc, rs in by.items():
    rs.sort(key=lambda r: r['pos'])
    deg = np.array([r['degree'] for r in rs], float)
    ch = np.full(len(rs), np.nan); c = np.concatenate([[0], np.cumsum(deg)])
    for i in range(5, len(rs) - 5):
        ch[i] = (c[i+6]-c[i+1])/5 - (c[i]-c[i-5])/5
    fam = np.array([{"H":0,"S":1,"B":2}[r['fam']] for r in rs])
    data[acc] = (fam, ch)
def junction_metric(fam_by):
    sh, hs = [], []
    for acc, (f0, ch) in data.items():
        f = fam_by[acc]; vals = ch[1:]; m = ~np.isnan(vals)
        sh.append(vals[m & (f[:-1] == 1) & (f[1:] == 0)])
        hs.append(vals[m & (f[:-1] == 0) & (f[1:] == 1)])
    return float(np.concatenate(sh).mean() - np.concatenate(hs).mean())
curves = []
for rep in range(20):
    curve = []
    for p in PS:
        curve.append(junction_metric({acc: degrade(f, p, rng) for acc, (f, ch) in data.items()}))
    curves.append(curve); print("proteines rep", rep, flush=True)
results["proteines_jonction"] = report_curve("Proteines metrique jonction", curves)

# --- Premiers ---
N = 20_000_000
sieve = np.ones(N + 1, bool); sieve[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
primes = np.where(sieve)[0].astype(float)
gaps = np.diff(primes); norm = gaps / np.log(primes[:-1])
print(f"\npremiers {len(primes)} ecarts {len(norm)} lag1 {np.corrcoef(norm[:-1], norm[1:])[0,1]:.4f}")
curves_lag, curves_alt = [], []
for rep in range(20):
    cl, ca = [], []
    for p in PS:
        g = degrade(norm, p, rng)
        cl.append(np.corrcoef(g[:-1], g[1:])[0, 1])
        # alternance : duree suivante moyenne, tercile bas moins haut
        q1, q2 = np.quantile(g, [1/3, 2/3])
        lo = g[1:][g[:-1] <= q1].mean(); hi = g[1:][g[:-1] > q2].mean()
        ca.append(lo - hi)
    curves_lag.append(cl); curves_alt.append(ca)
    print("premiers rep", rep, flush=True)
results["premiers_lag1"] = report_curve("Premiers lag-1 ecarts normalises", curves_lag)
results["premiers_alternance"] = report_curve("Premiers alternance terciles", curves_alt)

json.dump(results, open(f"{BASE}/docs/point_break_results.json", "w"), indent=1)
print("saved")
