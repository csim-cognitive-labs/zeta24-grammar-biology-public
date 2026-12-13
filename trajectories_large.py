import json, collections, statistics
rows=json.load(open("/home/hatch/workspace/grammar-biology-pilot/results_replication.json"))
by=collections.defaultdict(list)
for r in rows: by[r['acc']].append(r)
traj=[]
for acc,rs in by.items():
    rs.sort(key=lambda r:r['pos']); fams=[r['fam'] for r in rs]; i=0
    while i<len(rs):
        if fams[i]!="H": i+=1; continue
        j=i
        while j<len(rs) and fams[j]=="H": j+=1
        entry=fams[i-1] if i>0 else "start"; exit_=fams[j] if j<len(rs) else "end"
        run=rs[i:j]; deg=[r['degree'] for r in run]
        before=statistics.mean([r['degree'] for r in rs[max(0,i-5):i]]) if i>0 else deg[0]
        after=statistics.mean([r['degree'] for r in rs[j:j+5]]) if j<len(rs) else deg[-1]
        traj.append((entry,exit_,len(run),statistics.mean(deg),deg[0]-before,after-deg[-1]))
        i=j
print("trajectories",len(traj))
for length in [1,2,3,4,5]:
    sub=[t for t in traj if t[2]==length] if length<5 else [t for t in traj if t[2]>=5]
    print("length",length if length<5 else "5+","n",len(sub),"degree",round(statistics.mean(t[3] for t in sub),2),
          "birth",round(statistics.mean(t[4] for t in sub),2),"rupture",round(statistics.mean(t[5] for t in sub),2))
combos=collections.defaultdict(list)
for t in traj: combos[f"{t[0]}->H->{t[1]}"].append(t)
for k,v in sorted(combos.items(),key=lambda kv:-len(kv[1]))[:6]:
    print(k,"n",len(v),"degree",round(statistics.mean(t[3] for t in v),2),
          "birth",round(statistics.mean(t[4] for t in v),2),"rupture",round(statistics.mean(t[5] for t in v),2))
