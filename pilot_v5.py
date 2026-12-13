import json, collections, statistics, random
import numpy as np
rows=json.load(open("/home/hatch/workspace/grammar-biology-pilot/results_v3.json"))
by=collections.defaultdict(list)
for r in rows: by[r['acc']].append(r)
for rs in by.values(): rs.sort(key=lambda r:r['pos'])
def junction_metric(fam_by_acc):
    vals=collections.defaultdict(list)
    for acc,rs in by.items():
        fams=fam_by_acc[acc]; deg=[r['degree'] for r in rs]
        for i in range(5,len(rs)-5):
            change=statistics.mean(deg[i+1:i+6])-statistics.mean(deg[i-5:i])
            vals[f"{fams[i-1]}->{fams[i]}"].append(change)
    return statistics.mean(vals["S->H"])-statistics.mean(vals["H->S"]), {k:round(statistics.mean(v),3) for k,v in sorted(vals.items())}
orig={acc:[r['fam'] for r in rs] for acc,rs in by.items()}
obs,detail=junction_metric(orig)
print("observed junction metric S->H minus H->S",round(obs,3),detail)
rng=random.Random(0)
def control(name, make, n=200):
    vals=[]
    for _ in range(n):
        fam_by={acc:make([r['fam'] for r in rs]) for acc,rs in by.items()}
        vals.append(junction_metric(fam_by)[0])
    vals=np.array(vals)
    print(name,"mean",round(float(vals.mean()),3),"sd",round(float(vals.std()),3),
          "95% interval",[round(float(np.percentile(vals,2.5)),3),round(float(np.percentile(vals,97.5)),3)],
          "p(obs>=control)",round(float((vals>=obs).mean()),4))
    return vals
control("1 permutation composition", lambda f: rng.sample(f,len(f)))
def shuffle_runs(f):
    runs=[]; cur=f[0]; n=1
    for ch in f[1:]:
        if ch==cur: n+=1
        else: runs.append((cur,n)); cur=ch; n=1
    runs.append((cur,n)); rng.shuffle(runs)
    return [ch for ch,n in runs for _ in range(n)]
control("2 shuffle runs constant lengths", shuffle_runs)
# Markov transition matrix global
trans=collections.defaultdict(collections.Counter)
for fams in orig.values():
    for a,b in zip(fams,fams[1:]): trans[a][b]+=1
def markov(f):
    out=[f[0]]
    for _ in range(len(f)-1):
        c=trans[out[-1]]; tot=sum(c.values()); x=rng.random()*tot; s=0
        for k,v in c.items():
            s+=v
            if x<=s: out.append(k); break
    return out
control("3 Markov shuffle", markov, n=100)
# bootstrap by protein
accs=list(by); boot=[]
for _ in range(500):
    sample=[rng.choice(accs) for _ in accs]
    vals=collections.defaultdict(list)
    for acc in sample:
        rs=by[acc]; fams=orig[acc]; deg=[r['degree'] for r in rs]
        for i in range(5,len(rs)-5):
            change=statistics.mean(deg[i+1:i+6])-statistics.mean(deg[i-5:i])
            vals[f"{fams[i-1]}->{fams[i]}"].append(change)
    boot.append(statistics.mean(vals["S->H"])-statistics.mean(vals["H->S"]))
boot=np.array(boot)
print("bootstrap by protein metric mean",round(float(boot.mean()),3),
      "95% CI",[round(float(np.percentile(boot,2.5)),3),round(float(np.percentile(boot,97.5)),3)])
# split-half
rng.shuffle(accs); halves=[set(accs[:len(accs)//2]),set(accs[len(accs)//2:])]
for h in halves:
    sub={acc:orig[acc] for acc in h}
    # temporarily restrict by
    vals=collections.defaultdict(list)
    for acc in h:
        rs=by[acc]; fams=orig[acc]; deg=[r['degree'] for r in rs]
        for i in range(5,len(rs)-5):
            change=statistics.mean(deg[i+1:i+6])-statistics.mean(deg[i-5:i])
            vals[f"{fams[i-1]}->{fams[i]}"].append(change)
    print("split-half n proteins",len(h),"metric",round(statistics.mean(vals["S->H"])-statistics.mean(vals["H->S"]),3))
# negative control S runs vs H runs degree by length
for target in "HSB":
    degs=collections.defaultdict(list)
    for acc,rs in by.items():
        fams=orig[acc]; i=0
        while i<len(rs):
            if fams[i]!=target: i+=1; continue
            j=i
            while j<len(rs) and fams[j]==target: j+=1
            degs[min(j-i,5)].append(statistics.mean(r['degree'] for r in rs[i:j])); i=j
    print("run degree",target,{k:(round(statistics.mean(v),2),len(v)) for k,v in sorted(degs.items())})
