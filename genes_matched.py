import json, collections, statistics, random
import numpy as np
rows=json.load(open("/home/hatch/workspace/grammar-biology-pilot/genes_rows.json"))
# GC-matched analysis: bins of gc_win
for lo in [0.3,0.4,0.5,0.6]:
    j=[r for r in rows if r['label']==1 and lo<=r['gc_win']<lo+0.1]
    c=[r for r in rows if r['label']==0 and lo<=r['gc_win']<lo+0.1]
    if j and c:
        print(f"GC {lo:.1f}-{lo+0.1:.1f} n_j={len(j)} n_c={len(c)}",
              "abs_change",round(statistics.mean(r['abs_gc_change'] for r in j),4),"vs",round(statistics.mean(r['abs_gc_change'] for r in c),4),
              "trans",round(statistics.mean(r['trans'] for r in j),3),"vs",round(statistics.mean(r['trans'] for r in c),3),
              "alt",round(statistics.mean(r['alt'] for r in j),3),"vs",round(statistics.mean(r['alt'] for r in c),3))
# donor vs acceptor / strand not stored; exon length proxy unavailable
# dynamics AUC within GC-matched subsample
rng=random.Random(0)
j=[r for r in rows if r['label']==1]; c=[r for r in rows if r['label']==0]
bins=collections.defaultdict(list)
for r in c: bins[round(r['gc_win'],1)].append(r)
matched_c=[]
for r in j:
    pool=bins.get(round(r['gc_win'],1),[])
    if pool: matched_c.append(rng.choice(pool))
sub=j[:len(matched_c)]+matched_c
def auc(y,p):
    order=np.argsort(p); ranks=np.empty(len(p)); ranks[order]=np.arange(1,len(p)+1)
    pos=y.sum(); neg=len(y)-pos; return float((ranks[y==1].sum()-pos*(pos+1)/2)/(pos*neg))
# simple univariate AUCs on matched set
y=np.array([r['label'] for r in sub],float)
for f in ["gc_win","abs_gc_change","trans","alt","dwell"]:
    print("matched univariate AUC",f,round(auc(y,np.array([r[f] for r in sub],float)),3))
print("matched n",len(sub))
