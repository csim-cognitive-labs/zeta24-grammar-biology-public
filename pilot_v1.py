import json, collections, math, re, urllib.request, statistics
import numpy as np
classes={}
for aa in "AILMFVWY": classes[aa]="H"
for aa in "STNQ": classes[aa]="P"
for aa in "KRH": classes[aa]="+"
for aa in "DE": classes[aa]="-"
for aa in "GP": classes[aa]="B"
classes["C"]="C"
family={"H":"H","P":"S","+":"S","-":"S","C":"S","B":"B","X":"S"}  # hydrophobic / surface / breaker
seqs=[]; name=None; buf=[]
for line in open("/tmp/human.fasta"):
    if line.startswith(">"):
        if buf: seqs.append("".join(buf))
        buf=[]
    else: buf.append(line.strip())
if buf: seqs.append("".join(buf))
print("proteins",len(seqs),"residues",sum(len(s) for s in seqs))
state_seqs=["".join(classes.get(a,"X") for a in s) for s in seqs]
fam_seqs=["".join(family.get(c,"X") for c in s) for s in state_seqs]
trans=collections.Counter(); fam_trans=collections.Counter()
for s in state_seqs: trans.update(zip(s,s[1:]))
for s in fam_seqs: fam_trans.update(zip(s,s[1:]))
print("state transitions total",sum(trans.values()))
for a in "HP+-BC":
    tot=sum(trans[a,b] for b in "HP+-BC")
    print(a, {b:round(trans[a,b]/tot,3) for b in "HP+-BC" if trans[a,b]})
print("family transitions", {f"{a}->{b}":round(c/sum(fam_trans.values()),4) for (a,b),c in fam_trans.most_common()})
for k in (3,4,5):
    words=collections.Counter()
    for s in state_seqs:
        words.update(s[i:i+k] for i in range(len(s)-k+1))
    print(f"\nk={k} distinct patterns {len(words)} total {sum(words.values())}")
    print("top",words.most_common(12))
    # families: collapse to H/S/B shape
    fams=collections.Counter()
    for w,c in words.items(): fams["".join(family[ch] for ch in w)]+=c
    print("top families",fams.most_common(8))
# run-length meta-patterns: triples of runs (state,length bucket)
def runs(s):
    out=[]; cur=s[0]; n=1
    for ch in s[1:]:
        if ch==cur: n+=1
        else: out.append((cur,n)); cur=ch; n=1
    out.append((cur,n)); return out
meta=collections.Counter(); dwell=collections.defaultdict(list); junction=collections.Counter()
for s in fam_seqs:
    r=runs(s)
    for st,n in r: dwell[st].append(n)
    for (a,na),(b,nb),(c,nc) in zip(r,r[1:],r[2:]):
        bucket=lambda n:"1" if n==1 else "2" if n==2 else "3-4" if n<=4 else "5+"
        meta[f"{a}{bucket(na)}-{b}{bucket(nb)}-{c}{bucket(nc)}"]+=1
    for (a,na),(b,nb) in zip(r,r[1:]): junction[f"{a}->{b}"]+=1
print("\ndwell mean/median/max",{k:(round(statistics.mean(v),2),statistics.median(v),max(v)) for k,v in dwell.items()})
print("top meta-patterns (run triples)",meta.most_common(15))
# repetitions: k=5 state words repeated within same protein
rep_proteins=0; rep_words=0; tandem=0
for s in state_seqs:
    words=[s[i:i+5] for i in range(len(s)-4)]
    c=collections.Counter(words); repeated=sum(1 for w,n in c.items() if n>=3)
    if repeated: rep_proteins+=1; rep_words+=repeated
    tandem+=sum(1 for a,b in zip(words,words[5:]) if a==b)
print("proteins with a 5-pattern repeated >=3x",rep_proteins,"such patterns total",rep_words,"tandem 5-repeats",tandem)
# --- AlphaFold subset: composition vs grammar, learned weights ---
rows=json.load(open("/home/hatch/workspace/grammar-biology-pilot/results.json"))
# proteome k3 log-frequency as grammar feature
k3=collections.Counter()
for s in state_seqs: k3.update(s[i:i+3] for i in range(len(s)-2))
tot3=sum(k3.values())
by_acc=collections.defaultdict(list)
for r in rows: by_acc[r['acc']].append(r)
for acc,rs in by_acc.items():
    rs.sort(key=lambda r:r['pos']); states="".join(r['state'] for r in rs)
    for i,r in enumerate(rs):
        lo=max(0,i-7); hi=min(len(states)-2,i+6)
        vals=[math.log(k3[states[j:j+3]]/tot3) for j in range(lo,max(lo+1,hi))]
        r['word_logfreq']=statistics.mean(vals)
        r['low']=1 if r['plddt']<50 else 0
def auc(y,p):
    order=np.argsort(p); ranks=np.empty(len(p)); ranks[order]=np.arange(1,len(p)+1)
    # average ties roughly ignored
    pos=y.sum(); neg=len(y)-pos
    return (ranks[y==1].sum()-pos*(pos+1)/2)/(pos*neg)
def fit_eval(feats):
    accs=sorted(by_acc); rng=np.random.RandomState(0); rng.shuffle(accs)
    test=set(accs[:5]); tr=[r for r in rows if r['acc'] not in test]; te=[r for r in rows if r['acc'] in test]
    Xtr=np.array([[r[f] for f in feats] for r in tr],float); ytr=np.array([r['low'] for r in tr],float)
    Xte=np.array([[r[f] for f in feats] for r in te],float); yte=np.array([r['low'] for r in te],float)
    mu,sd=Xtr.mean(0),Xtr.std(0)+1e-9; Xtr=(Xtr-mu)/sd; Xte=(Xte-mu)/sd
    Xtr=np.c_[np.ones(len(Xtr)),Xtr]; Xte=np.c_[np.ones(len(Xte)),Xte]
    w=np.zeros(Xtr.shape[1])
    for _ in range(800):
        p=1/(1+np.exp(-Xtr@w)); g=Xtr.T@(p-ytr)/len(ytr)+0.001*np.r_[0,w[1:]]; w-=0.5*g
    pte=1/(1+np.exp(-Xte@w))
    return round(float(auc(yte,pte)),3), {f:round(float(wi),3) for f,wi in zip(feats,w[1:])}, sorted(test)
print("\nAlphaFold low-pLDDT prediction, test proteins held out:")
print("composition only",fit_eval(["hydro","breaker","charge"]))
print("grammar only",fit_eval(["trans","dwell","balance","defect","word_logfreq"]))
print("composition+grammar",fit_eval(["hydro","breaker","charge","trans","dwell","balance","defect","word_logfreq"]))
# --- PAE domain boundaries for shorter proteins ---
def get(url):
    with urllib.request.urlopen(url,timeout=60) as r: return r.read().decode()
boundary_scores=[]; defects=[]; hydros=[]
for acc,rs in by_acc.items():
    if len(rs)>800: continue
    try:
        meta=json.loads(get(f"https://alphafold.ebi.ac.uk/api/prediction/{acc}"))[0]
        pae=json.loads(get(meta["paeDocUrl"]))[0]["predicted_aligned_error"]
    except Exception as e:
        print(acc,"PAE skip",e); continue
    pae=np.array(pae,float); n=len(pae); W=20
    rs=sorted(rs,key=lambda r:r['pos'])
    for i in range(W,n-W):
        # boundary: mean PAE across cut vs within sides
        across=pae[i-W:i,i:i+W].mean(); within=(pae[i-W:i,i-W:i].mean()+pae[i:i+W,i:i+W].mean())/2
        boundary_scores.append(across-within); defects.append(rs[i]['defect']); hydros.append(rs[i]['hydro'])
    print(acc,"PAE",n)
def spearman(x,y):
    rx=np.argsort(np.argsort(x)); ry=np.argsort(np.argsort(y))
    return round(float(np.corrcoef(rx,ry)[0,1]),3)
print("PAE boundary residues",len(boundary_scores))
print("defect vs PAE boundary Spearman",spearman(defects,boundary_scores))
print("hydro vs PAE boundary Spearman",spearman(hydros,boundary_scores))
