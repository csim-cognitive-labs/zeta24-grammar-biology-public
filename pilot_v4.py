import json, collections, statistics
import numpy as np
rows=json.load(open("/home/hatch/workspace/grammar-biology-pilot/results_v3.json"))
by=collections.defaultdict(list)
for r in rows: by[r['acc']].append(r)
trajectories=[]
for acc,rs in by.items():
    rs.sort(key=lambda r:r['pos']); fams=[r['fam'] for r in rs]
    i=0
    while i<len(rs):
        if fams[i]!="H": i+=1; continue
        j=i
        while j<len(rs) and fams[j]=="H": j+=1
        entry=fams[i-1] if i>0 else "start"; exit_=fams[j] if j<len(rs) else "end"
        run=rs[i:j]; deg=[r['degree'] for r in run]
        before=statistics.mean([r['degree'] for r in rs[max(0,i-5):i]]) if i>0 else deg[0]
        after=statistics.mean([r['degree'] for r in rs[j:j+5]]) if j<len(rs) else deg[-1]
        trajectories.append(dict(acc=acc,entry=entry,exit=exit_,length=len(run),
            mean_deg=statistics.mean(deg),max_deg=max(deg),birth=deg[0]-before,
            rupture=after-deg[-1],plddt=statistics.mean(r['plddt'] for r in run)))
        i=j
print("H-trajectories",len(trajectories),"proteins",len(by))
for length in [1,2,3,4,5]:
    sub=[t for t in trajectories if t['length']==length] if length<5 else [t for t in trajectories if t['length']>=5]
    label=str(length) if length<5 else "5+"
    print("run length",label,"n",len(sub),"mean degree",round(statistics.mean(t['mean_deg'] for t in sub),2),
          "birth",round(statistics.mean(t['birth'] for t in sub),2),"rupture",round(statistics.mean(t['rupture'] for t in sub),2))
print("\nentry->exit trajectories")
combos=collections.defaultdict(list)
for t in trajectories: combos[f"{t['entry']}->H->{t['exit']}"].append(t)
for k,v in sorted(combos.items(),key=lambda kv:-len(kv[1])):
    print(k,"n",len(v),"proteins",len(set(t['acc'] for t in v)),
          "mean length",round(statistics.mean(t['length'] for t in v),2),
          "mean degree",round(statistics.mean(t['mean_deg'] for t in v),2),
          "birth",round(statistics.mean(t['birth'] for t in v),2),
          "rupture",round(statistics.mean(t['rupture'] for t in v),2))
# trajectory shape classes by degree profile thirds
shapes=collections.Counter(); shape_deg=collections.defaultdict(list)
for t in trajectories:
    if t['length']<3: continue
    # use birth/rupture signs
    b="+" if t['birth']>0.5 else "-" if t['birth']<-0.5 else "0"
    r="+" if t['rupture']>0.5 else "-" if t['rupture']<-0.5 else "0"
    shapes[f"birth{b}/rupture{r}"]+=1; shape_deg[f"birth{b}/rupture{r}"].append(t['mean_deg'])
print("\nshapes length>=3",shapes.most_common())
print({k:round(statistics.mean(v),2) for k,v in shape_deg.items()})
# repetition across proteins: same entry/length-bucket/exit trajectory in many proteins
rep=collections.defaultdict(set)
for t in trajectories:
    bucket=t['length'] if t['length']<5 else "5+"
    rep[f"{t['entry']}->H{bucket}->{t['exit']}"].add(t['acc'])
print("\nmost widespread trajectories",sorted(((k,len(v)) for k,v in rep.items()),key=lambda x:-x[1])[:10])
def spearman(x,y):
    rx=np.argsort(np.argsort(x)); ry=np.argsort(np.argsort(y)); return round(float(np.corrcoef(rx,ry)[0,1]),3)
print("length vs mean degree",spearman([t['length'] for t in trajectories],[t['mean_deg'] for t in trajectories]))
print("birth vs mean degree",spearman([t['birth'] for t in trajectories],[t['mean_deg'] for t in trajectories]))
json.dump(trajectories,open("/home/hatch/workspace/grammar-biology-pilot/trajectories_v4.json","w"))
