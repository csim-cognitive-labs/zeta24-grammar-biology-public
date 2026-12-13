import json, urllib.request, collections, statistics, math
import numpy as np
rows=json.load(open("/home/hatch/workspace/grammar-biology-pilot/results.json"))
by_acc=collections.defaultdict(list)
for r in rows: by_acc[r['acc']].append(r)
def get(url):
    with urllib.request.urlopen(url,timeout=60) as r: return r.read().decode()
family={"H":"H","P":"S","+":"S","-":"S","C":"S","B":"B"}
all_rows=[]
for acc,rs in by_acc.items():
    rs.sort(key=lambda r:r['pos'])
    try:
        meta=json.loads(get(f"https://alphafold.ebi.ac.uk/api/prediction/{acc}"))[0]
        pdb=get(meta["pdbUrl"])
    except Exception as e:
        print(acc,"skip",e); continue
    coords={}
    for line in pdb.splitlines():
        if line.startswith("ATOM") and line[12:16].strip() in ("CA","CB"):
            res=int(line[22:26]); atom=line[12:16].strip()
            if atom=="CB" or res not in coords:
                coords[res]=np.array([float(line[30:38]),float(line[38:46]),float(line[46:54])])
    pos=sorted(coords); idx={p:i for i,p in enumerate(pos)}
    C=np.array([coords[p] for p in pos])
    d=np.sqrt(((C[:,None,:]-C[None,:,:])**2).sum(-1))
    seq_sep=np.abs(np.array(pos)[:,None]-np.array(pos)[None,:])
    contact=(d<8)&(seq_sep>=12)
    degree=contact.sum(1); long_range=((d<8)&(seq_sep>=24)).sum(1)
    for r in rs:
        if r['pos'] in idx:
            i=idx[r['pos']]; r=dict(r); r['degree']=int(degree[i]); r['long_range']=int(long_range[i])
            r['family']=family[r['state']]; all_rows.append(r)
    print(acc,len(pos),"contacts/residue",round(float(degree.mean()),2))
print("residues",len(all_rows))
for fam in "HSB":
    sub=[r for r in all_rows if r['family']==fam]
    print(fam,"n",len(sub),"mean degree",round(statistics.mean(r['degree'] for r in sub),2),"long-range",round(statistics.mean(r['long_range'] for r in sub),2))
# transition into residue vs degree
trans_deg=collections.defaultdict(list)
by=collections.defaultdict(list)
for r in all_rows: by[r['acc']].append(r)
for acc,rs in by.items():
    rs.sort(key=lambda r:r['pos'])
    for a,b in zip(rs,rs[1:]):
        if b['pos']==a['pos']+1: trans_deg[f"{family[a['state']]}->{family[b['state']]}"].append(b['degree'])
print("degree by incoming family transition",{k:round(statistics.mean(v),2) for k,v in sorted(trans_deg.items())})
def spearman(x,y):
    rx=np.argsort(np.argsort(x)); ry=np.argsort(np.argsort(y)); return round(float(np.corrcoef(rx,ry)[0,1]),3)
for f in ["hydro","breaker","trans","dwell","balance","defect"]:
    print(f,"vs contact degree",spearman([r[f] for r in all_rows],[r['degree'] for r in all_rows]),
          "vs long-range",spearman([r[f] for r in all_rows],[r['long_range'] for r in all_rows]))
# junction: defect vs change in degree along sequence
chg=[]; dfc=[]
for acc,rs in by.items():
    rs.sort(key=lambda r:r['pos'])
    for a,b in zip(rs,rs[1:]):
        if b['pos']==a['pos']+1: chg.append(abs(b['degree']-a['degree'])); dfc.append(a['defect'])
print("defect vs |degree change| at junction",spearman(dfc,chg),"n",len(chg))
# predict high interaction degree, protein split, learned weights
med=statistics.median(r['degree'] for r in all_rows)
for r in all_rows: r['high']=1 if r['degree']>med else 0
def auc(y,p):
    order=np.argsort(p); ranks=np.empty(len(p)); ranks[order]=np.arange(1,len(p)+1)
    pos=y.sum(); neg=len(y)-pos; return (ranks[y==1].sum()-pos*(pos+1)/2)/(pos*neg)
def fit_eval(feats):
    accs=sorted(by); rng=np.random.RandomState(0); rng.shuffle(accs); test=set(accs[:5])
    tr=[r for r in all_rows if r['acc'] not in test]; te=[r for r in all_rows if r['acc'] in test]
    Xtr=np.array([[r[f] for f in feats] for r in tr],float); ytr=np.array([r['high'] for r in tr],float)
    Xte=np.array([[r[f] for f in feats] for r in te],float); yte=np.array([r['high'] for r in te],float)
    mu,sd=Xtr.mean(0),Xtr.std(0)+1e-9; Xtr=np.c_[np.ones(len(Xtr)),(Xtr-mu)/sd]; Xte=np.c_[np.ones(len(Xte)),(Xte-mu)/sd]
    w=np.zeros(Xtr.shape[1])
    for _ in range(800):
        p=1/(1+np.exp(-Xtr@w)); w-=0.5*(Xtr.T@(p-ytr)/len(ytr)+0.001*np.r_[0,w[1:]])
    return round(float(auc(yte,1/(1+np.exp(-Xte@w)))),3),{f:round(float(wi),3) for f,wi in zip(feats,w[1:])}
print("predict high contact degree: composition",fit_eval(["hydro","breaker","charge"]))
print("grammar dynamics",fit_eval(["trans","dwell","balance","defect"]))
print("combined",fit_eval(["hydro","breaker","charge","trans","dwell","balance","defect"]))
json.dump(all_rows,open("/home/hatch/workspace/grammar-biology-pilot/results_v2.json","w"))
