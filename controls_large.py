import json, collections, statistics, random
import numpy as np
rows=json.load(open("/home/hatch/workspace/grammar-biology-pilot/results_replication.json"))
by=collections.defaultdict(list)
for r in rows: by[r['acc']].append(r)
for rs in by.values(): rs.sort(key=lambda r:r['pos'])
# precompute degree change per position
data={}
for acc,rs in by.items():
    deg=np.array([r['degree'] for r in rs],float)
    ch=np.full(len(rs),np.nan)
    c=np.concatenate([[0],np.cumsum(deg)])
    for i in range(5,len(rs)-5):
        ch[i]=(c[i+6]-c[i+1])/5-(c[i]-c[i-5])/5
    data[acc]=(np.array([r['fam'] for r in rs]),ch)
def metric(fam_by):
    sh=[]; hs=[]
    for acc,(fams,ch) in data.items():
        f=fam_by[acc]; prev=f[:-1]; curr=f[1:]; vals=ch[1:]
        m=~np.isnan(vals)
        sh.append(vals[m & (prev=="S") & (curr=="H")]); hs.append(vals[m & (prev=="H") & (curr=="S")])
    return float(np.concatenate(sh).mean()-np.concatenate(hs).mean())
orig={acc:f for acc,(f,ch) in data.items()}
obs=metric(orig); print("observed",round(obs,3),"proteins",len(by),"residues",len(rows),flush=True)
rng=np.random.RandomState(0)
def control(name,make,n=100):
    vals=np.array([metric({acc:make(f) for acc,f in orig.items()}) for _ in range(n)])
    print(name,"mean",round(float(vals.mean()),3),"sd",round(float(vals.std()),3),
          "95%",[round(float(np.percentile(vals,2.5)),3),round(float(np.percentile(vals,97.5)),3)],
          "p",round(float((vals>=obs).mean()),4),flush=True)
control("permutation",lambda f:rng.permutation(f))
def shuffle_runs(f):
    runs=[]; cur=f[0]; n=1
    for ch in f[1:]:
        if ch==cur: n+=1
        else: runs.append((cur,n)); cur=ch; n=1
    runs.append((cur,n)); rng.shuffle(runs)
    return np.array([ch for ch,n in runs for _ in range(n)])
control("shuffle runs",shuffle_runs)
trans=collections.defaultdict(collections.Counter)
for f in orig.values():
    for a,b in zip(f,f[1:]): trans[a][b]+=1
probs={a:np.array([trans[a][b] for b in "HSB"],float) for a in "HSB"}
for a in probs: probs[a]/=probs[a].sum()
def markov(f):
    out=[f[0]]
    for _ in range(len(f)-1): out.append(rng.choice(list("HSB"),p=probs[out[-1]]))
    return np.array(out)
control("markov",markov,n=50)
