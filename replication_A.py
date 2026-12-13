import json, urllib.request, collections, statistics, re, random
import numpy as np
from concurrent.futures import ThreadPoolExecutor
classes={}
for aa in "AILMFVWY": classes[aa]="H"
for aa in "STNQ": classes[aa]="P"
for aa in "KRH": classes[aa]="+"
for aa in "DE": classes[aa]="-"
for aa in "GP": classes[aa]="B"
classes["C"]="C"
family={"H":"H","P":"S","+":"S","-":"S","C":"S","B":"B","X":"S"}
proteins=[]; acc=None; buf=[]
for line in open("/tmp/human.fasta"):
    if line.startswith(">"):
        if acc and buf: proteins.append((acc,"".join(buf)))
        m=re.search(r"\|([A-Z0-9]+)\|",line); acc=m.group(1) if m else None; buf=[]
    else: buf.append(line.strip())
if acc and buf: proteins.append((acc,"".join(buf)))
used={'Q16570', 'Q9UBL6', 'A0A1W2PPK0', 'O60488', 'O60568', 'P54317', 'Q9H205', 'O43194', 'A0AAG2TUN3', 'O15488', 'Q9NZP8', 'A0A1W2PQJ5', 'Q8TD20', 'P20138', 'Q9GZX5', 'Q9NXU5', 'Q9GZM6', 'P0C7N1', 'P06734', 'Q6P1M0', 'Q9Y6U3', 'A0A1W2PR64', 'Q8WZ55', 'Q9NWW9', 'O95433', 'Q86YN1', 'Q8IWU9', 'Q86XK7', 'O14495', 'P56537', 'P0C645', 'Q9NVQ4', 'Q8ND25', 'Q13685', 'Q8N609', 'Q86SZ2', 'O75953', 'P26583', 'Q7LGA3', 'Q8TBE9', 'O43709', 'P62829', 'Q02363', 'O94921', 'Q8NGI8', 'Q5HYR2', 'Q86VG3', 'Q4KMQ1', 'Q8N1N2', 'Q96P16', 'Q96BP3', 'Q8NGY3', 'Q96DR5', 'Q86SE8', 'Q9Y6X4', 'O94941', 'Q75MW2', 'Q8IYX8', 'Q9H609', 'P37268', 'Q13887', 'Q8NG94', 'O95447', 'Q9HAD4', 'Q96PY0', 'Q86TD4', 'Q147U1', 'Q5VT66', 'Q13596', 'P14210', 'P18065', 'Q9H469', 'O00116', 'Q9GZP4', 'Q96PQ1', 'Q10586', 'Q8NGH6', 'O60760', 'Q05513', 'Q8IX05', 'P23327', 'Q8WZ94', 'Q96CS7', 'Q9H3N8', 'Q03169', 'Q9NRF9', 'Q14914', 'Q9BYQ4', 'P58417', 'Q9BWF3', 'Q8N556', 'P37287', 'Q969N2', 'Q6MZQ0', 'P30084', 'Q8WWV3', 'P49765', 'Q6P6C2', 'Q2QD12', 'Q8N9W6', 'Q8TCB7', 'Q8N9I9', 'Q8NAC3', 'P18848', 'Q5VXU1', 'Q9BVG4', 'O95391', 'Q53LP3', 'A6ND01', 'Q96IY1', 'Q92802', 'Q13007', 'Q15013', 'Q8N3Z3', 'P18577', 'P24864', 'O60234', 'Q13643', 'P41134', 'Q6P1J9', 'Q9BUX1', 'Q8NHH9', 'O60774', 'Q8IYG6', 'Q96K75', 'Q9Y426', 'Q9GZZ6', 'A0A0D9SF12', 'Q9HBM0', 'Q9UBG7', 'Q8WZA9', 'P23526', 'A8K4G0', 'Q8NGT9', 'Q8N5J4', 'P22003', 'Q9UKI9', 'Q96T83', 'P35243', 'Q9NZL4', 'Q9BSA4', 'P39905', 'Q8NGR4', 'Q9HCI7', 'P78329', 'Q9C098', 'P02765', 'Q9BV44', 'O14595', 'P15813', 'Q8N511', 'P11678', 'P07355', 'O75449', 'P31275', 'Q3B820', 'Q5VTJ3', 'Q7Z5D8', 'Q8N1E6', 'Q8WVX9', 'Q13671', 'P02749', 'Q16649', 'Q8NHQ8', 'Q9UM00', 'Q6T310', 'P82912', 'Q6UXX9', 'Q9H1K4', 'A0A0G2JN53', 'Q8NHL6', 'O75081', 'Q9H343', 'Q8NGG6', 'Q9BRJ9', 'Q9H0C3', 'A8MUZ8', 'P46109', 'P30048', 'Q9UH90', 'P11226', 'Q8N2B8', 'Q8WWW8', 'Q8IUR0', 'Q9NVV4', 'Q13795', 'P59540', 'O95072', 'P22695', 'Q8TB45', 'Q9Y2I8', 'Q86UY6', 'O43474', 'Q9Y223', 'Q92901', 'P20783', 'Q9ULM2', 'Q7Z7G2', 'P20700', 'Q6GMV2', 'Q8N752', 'Q9UK53', 'Q8TED0', 'P48735', 'Q99985', 'Q9H342', 'Q9H300', 'Q8N4S9', 'Q96BS2', 'Q9UGQ2', 'Q9Y5P6', 'Q96AQ2', 'Q86TJ5', 'Q8IXQ9', 'P0DMU9', 'P02538', 'Q9BQB6', 'P47890', 'Q6ZN57', 'P52292', 'P08697', 'P0DJR0', 'P0DMV0', 'Q9H5I1', 'A0AAG2SUK6', 'P55287', 'Q86UN3', 'Q9NXH9', 'Q6Q0C0', 'P16519', 'Q86UF1', 'Q8N3Y3', 'Q8TED9', 'P36542', 'Q9HBH0', 'Q76EJ3', 'O43320', 'Q96DP5', 'P42357', 'Q9NSC7', 'Q8TAD2', 'Q8NCA5', 'Q8IYT1', 'Q16820', 'Q96QV6', 'Q9H0C8', 'Q5VU92', 'Q5T6R2', 'P47755'}
candidates=[(a,s) for a,s in proteins if 120<=len(s)<=800 and a not in used]
random.Random(2027).shuffle(candidates); candidates=candidates[:2000]
print("candidates",len(candidates))
def get(url):
    with urllib.request.urlopen(url,timeout=60) as r: return r.read().decode()
def fetch(item):
    acc,seq=item
    try:
        meta=json.loads(get(f"https://alphafold.ebi.ac.uk/api/prediction/{acc}"))[0]
        pdb=get(meta["pdbUrl"])
    except Exception:
        return None
    coords={}; plddt={}
    for line in pdb.splitlines():
        if line.startswith("ATOM"):
            res=int(line[22:26]); atom=line[12:16].strip()
            if atom=="CA": plddt[res]=float(line[60:66])
            if atom in ("CA","CB") and (atom=="CB" or res not in coords):
                coords[res]=np.array([float(line[30:38]),float(line[38:46]),float(line[46:54])])
    pos=sorted(coords)
    if len(pos)<100: return None
    C=np.array([coords[p] for p in pos]); d=np.sqrt(((C[:,None,:]-C[None,:,:])**2).sum(-1))
    sep=np.abs(np.array(pos)[:,None]-np.array(pos)[None,:])
    degree=((d<8)&(sep>=12)).sum(1); longr=((d<8)&(sep>=24)).sum(1)
    states="".join(classes.get(a,"X") for a in seq); fams="".join(family[c] for c in states)
    rows=[]
    for i,p in enumerate(pos):
        if p-1>=len(seq): continue
        lo=max(0,p-8); hi=min(len(seq),p+7); win=fams[lo:hi]
        rows.append(dict(acc=acc,pos=p,state=states[p-1],fam=fams[p-1],
            prev_fam=fams[p-2] if p>=2 else fams[p-1],
            next_fam=fams[p] if p<len(fams) else fams[p-1],
            hydro=win.count("H")/len(win), breaker=win.count("B")/len(win),
            trans=sum(1 for a,b in zip(win,win[1:]) if a!=b)/max(1,len(win)-1),
            plddt=plddt.get(p,0), degree=int(degree[i]), long_range=int(longr[i])))
    return rows
all_rows=[]
with ThreadPoolExecutor(max_workers=8) as ex:
    for rows in ex.map(fetch,candidates):
        if rows: all_rows.extend(rows)
print("proteins fetched",len(set(r['acc'] for r in all_rows)),"residues",len(all_rows))
by=collections.defaultdict(list)
for r in all_rows: by[r['acc']].append(r)
# junction dynamics: degree change after vs before, by incoming transition
junction=collections.defaultdict(list); birth=collections.defaultdict(list)
for acc,rs in by.items():
    rs.sort(key=lambda r:r['pos']); deg=[r['degree'] for r in rs]
    for i,r in enumerate(rs):
        if 5<=i<len(rs)-5:
            change=statistics.mean(deg[i+1:i+6])-statistics.mean(deg[i-5:i])
            key=f"{r['prev_fam']}->{r['fam']}"
            junction[key].append(change); birth[key].append(1 if change>0.5 else 0)
            r['deg_change']=change
print("junction: mean degree change after-before, birth rate, n")
for k in sorted(junction):
    v=junction[k]; print(k,round(statistics.mean(v),3),round(statistics.mean(birth[k]),3),len(v))
# regime defect v3: incoming change weighted by run lengths around junction
for acc,rs in by.items():
    rs.sort(key=lambda r:r['pos']); fams=[r['fam'] for r in rs]
    for i,r in enumerate(rs):
        # run length before and after
        before=1
        while i-before>=0 and fams[i-before]==r['prev_fam']: before+=1
        after=1
        while i+after<len(fams) and fams[i+after]==r['fam']: after+=1
        change=0 if r['prev_fam']==r['fam'] else 1
        r['regime_defect']=change*min(before,after)
        r['entry_H']=1 if r['prev_fam']!="H" and r['fam']=="H" else 0
        r['exit_H']=1 if r['prev_fam']=="H" and r['fam']!="H" else 0
        r['persist_H']=1 if r['prev_fam']=="H" and r['fam']=="H" else 0
def spearman(x,y):
    rx=np.argsort(np.argsort(x)); ry=np.argsort(np.argsort(y)); return round(float(np.corrcoef(rx,ry)[0,1]),3)
sub=[r for r in all_rows if 'deg_change' in r]
for f in ["regime_defect","entry_H","exit_H","persist_H","hydro","trans","breaker"]:
    print(f,"vs degree",spearman([r[f] for r in all_rows],[r['degree'] for r in all_rows]),
          "vs deg_change",spearman([r[f] for r in sub],[r['deg_change'] for r in sub]),
          "vs plddt",spearman([r[f] for r in all_rows],[r['plddt'] for r in all_rows]))
def auc(y,p):
    order=np.argsort(p); ranks=np.empty(len(p)); ranks[order]=np.arange(1,len(p)+1)
    pos=y.sum(); neg=len(y)-pos; return (ranks[y==1].sum()-pos*(pos+1)/2)/(pos*neg)
def fit_eval(feats,target):
    accs=sorted(by); rng=np.random.RandomState(1); rng.shuffle(accs); test=set(accs[:40])
    tr=[r for r in all_rows if r['acc'] not in test]; te=[r for r in all_rows if r['acc'] in test]
    Xtr=np.array([[r[f] for f in feats] for r in tr],float); ytr=np.array([r[target] for r in tr],float)
    Xte=np.array([[r[f] for f in feats] for r in te],float); yte=np.array([r[target] for r in te],float)
    mu,sd=Xtr.mean(0),Xtr.std(0)+1e-9; Xtr=np.c_[np.ones(len(Xtr)),(Xtr-mu)/sd]; Xte=np.c_[np.ones(len(Xte)),(Xte-mu)/sd]
    w=np.zeros(Xtr.shape[1])
    for _ in range(600):
        p=1/(1+np.exp(-Xtr@w)); w-=0.5*(Xtr.T@(p-ytr)/len(ytr)+0.001*np.r_[0,w[1:]])
    return round(float(auc(yte,1/(1+np.exp(-Xte@w)))),3)
med=statistics.median(r['degree'] for r in all_rows)
for r in all_rows:
    r['high_deg']=1 if r['degree']>med else 0; r['low_plddt']=1 if r['plddt']<50 else 0
comp=["hydro","breaker"]; dyn=["trans","regime_defect","entry_H","exit_H","persist_H"]
for target in ["high_deg","low_plddt"]:
    print(target,"composition",fit_eval(comp,target),"dynamics",fit_eval(dyn,target),"combined",fit_eval(comp+dyn,target))
json.dump(all_rows,open("/home/hatch/workspace/grammar-biology-pilot/results_replication.json","w"))
