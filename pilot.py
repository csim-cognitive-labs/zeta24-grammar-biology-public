import json, urllib.request, math, statistics
proteins=["P04637","P00533","P38398","P01116","P0DTC2","P68871","P69905","P02647","P02768","P01308","P10599","P04040","P00441","P37840","P10636","P49768","Q9H4B7","P62988","P60709","P07437"]
def get(url):
    with urllib.request.urlopen(url,timeout=30) as r: return r.read().decode()
classes={}
for aa in "AILMFVWY": classes[aa]="H"  # hydrophobic
for aa in "STNQ": classes[aa]="P"      # polar
for aa in "KRH": classes[aa]="+"
for aa in "DE": classes[aa]="-"
for aa in "GP": classes[aa]="B"        # breaker/flexible
classes["C"]="C"
rows=[]
for acc in proteins:
    try:
        meta=json.loads(get(f"https://alphafold.ebi.ac.uk/api/prediction/{acc}"))[0]
        seq=meta["uniprotSequence"]; pdb=get(meta["pdbUrl"])
    except Exception as e:
        print(acc,"skip",e); continue
    plddt={}
    for line in pdb.splitlines():
        if line.startswith("ATOM") and line[12:16].strip()=="CA":
            plddt[int(line[22:26])]=float(line[60:66])
    states=[classes.get(a,"X") for a in seq]
    W=15
    for i in range(len(seq)):
        lo=max(0,i-W//2); hi=min(len(seq),lo+W); lo=max(0,hi-W)
        win=states[lo:hi]
        trans=sum(1 for a,b in zip(win,win[1:]) if a!=b)/max(1,len(win)-1)
        # dwell: mean run length in window
        runs=[]; cur=1
        for a,b in zip(win,win[1:]):
            if a==b: cur+=1
            else: runs.append(cur); cur=1
        runs.append(cur); dwell=sum(runs)/len(runs)
        breaker=win.count("B")/len(win); hydro=win.count("H")/len(win)
        charge=abs(win.count("+")-win.count("-"))/len(win)
        # weighted orientation balance: signed transitions H->P/+/- minus reverse, weights = distance from centre (tent)
        bal=0.0; tot=0.0
        for j,(a,b) in enumerate(zip(win,win[1:])):
            w=1-abs(j-(len(win)-2)/2)/max(1,(len(win)-1)/2)
            s=0
            if a=="H" and b in "P+-": s=1
            elif b=="H" and a in "P+-": s=-1
            bal+=w*s; tot+=w
        bal=bal/tot if tot else 0
        defect=trans+breaker+abs(bal)  # junction defect score v0
        if i+1 in plddt:
            rows.append(dict(acc=acc,pos=i+1,aa=seq[i],state=states[i],plddt=plddt[i+1],trans=trans,dwell=dwell,breaker=breaker,hydro=hydro,charge=charge,balance=bal,defect=defect))
    print(acc,len(seq),"mean pLDDT",round(statistics.mean(plddt.values()),1))
def spearman(x,y):
    def ranks(v):
        s=sorted(range(len(v)),key=lambda i:v[i]); r=[0]*len(v); i=0
        while i<len(v):
            j=i
            while j+1<len(v) and v[s[j+1]]==v[s[i]]: j+=1
            avg=(i+j)/2+1
            for k in range(i,j+1): r[s[k]]=avg
            i=j+1
        return r
    rx,ry=ranks(x),ranks(y); mx,my=statistics.mean(rx),statistics.mean(ry)
    num=sum((a-mx)*(b-my) for a,b in zip(rx,ry)); den=math.sqrt(sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))
    return num/den
print("\nResidues:",len(rows),"proteins:",len(set(r['acc'] for r in rows)))
for f in ["trans","dwell","breaker","hydro","charge","balance","defect"]:
    print(f,"Spearman vs pLDDT:",round(spearman([r[f] for r in rows],[r['plddt'] for r in rows]),3))
low=[r for r in rows if r['plddt']<50]; high=[r for r in rows if r['plddt']>=90]
for f in ["trans","dwell","breaker","hydro","defect"]:
    print(f,"low pLDDT mean",round(statistics.mean(r[f] for r in low),3),"high",round(statistics.mean(r[f] for r in high),3),"n_low",len(low),"n_high",len(high))
json.dump(rows,open("/home/hatch/workspace/grammar-biology-pilot/results.json","w"))
