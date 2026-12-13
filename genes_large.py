import gzip, collections, statistics, random, re, urllib.request, json, math
import numpy as np
CHROMS=["17","19","21","22","X"]
# GENCODE
print("download GENCODE",flush=True)
urllib.request.urlretrieve("https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_47/gencode.v47.annotation.gtf.gz","/tmp/gencode.gtf.gz")
exons_by_chr=collections.defaultdict(list)
with gzip.open("/tmp/gencode.gtf.gz","rt") as f:
    for line in f:
        if line.startswith("#"): continue
        p=line.rstrip("\n").split("\t")
        if len(p)<9 or p[2]!="exon" or 'gene_type "protein_coding"' not in p[8]: continue
        chrom=p[0].replace("chr","")
        if chrom not in CHROMS: continue
        m=re.search(r'gene_id "([^"]+)"',p[8]); gene=m.group(1) if m else "?"
        exons_by_chr[chrom].append((int(p[3]),int(p[4]),p[6],gene))
for c in CHROMS: print(c,"exons",len(set(exons_by_chr[c])),flush=True)

def gc(s): return (s.count("G")+s.count("C"))/max(1,len(s))
def features(seq,center):
    before=seq[center-51:center-1]; after=seq[center:center+50]; win=seq[center-25:center+25]
    states="".join("H" if ch in "GC" else "S" for ch in win)
    trans=sum(1 for a,b in zip(states,states[1:]) if a!=b)/max(1,len(states)-1)
    alt=sum(1 for i in range(len(states)-2) if states[i]!=states[i+1] and states[i+1]!=states[i+2])/max(1,len(states)-2)
    runs=[]; cur=states[0]; n=1
    for ch in states[1:]:
        if ch==cur: n+=1
        else: runs.append(n); cur=ch; n=1
    runs.append(n)
    return dict(gc_before=gc(before),gc_after=gc(after),gc_change=gc(after)-gc(before),
                abs_gc_change=abs(gc(after)-gc(before)),gc_win=gc(win),trans=trans,alt=alt,
                dwell=statistics.mean(runs),max_run=max(runs))
rng=random.Random(0)
all_rows=[]; pattern_j=collections.Counter(); pattern_c=collections.Counter()
for chrom in CHROMS:
    print("chr",chrom,flush=True)
    url=f"https://ftp.ensembl.org/pub/release-112/fasta/homo_sapiens/dna/Homo_sapiens.GRCh38.dna.chromosome.{chrom}.fa.gz"
    with urllib.request.urlopen(url,timeout=120) as r:
        seq=gzip.decompress(r.read()).decode().split("\n",1)[1].replace("\n","").upper()
    exons=sorted(set(exons_by_chr[chrom]))
    bounds={}
    for s,e,st,gene in exons:
        bounds.setdefault(s,gene); bounds.setdefault(e,gene)
    centers=[b for b in sorted(bounds) if 100<b<len(seq)-100]
    # matched controls: random positions, matched later by gc_win bin in analysis; here sample same n, far from bounds
    bound_set=set(centers); controls=[]
    while len(controls)<len(centers):
        c=rng.randrange(1000,len(seq)-1000)
        if all(abs(c-b)>200 for b in centers[::50]): controls.append(c)
    for c in centers:
        r=features(seq,c); r.update(chrom=chrom,label=1,gene=bounds[c]); all_rows.append(r)
        w="".join("H" if ch in "GC" else "S" for ch in seq[c-25:c+25])
        pattern_j.update(w[i:i+5] for i in range(len(w)-4))
    for c in controls:
        r=features(seq,c); r.update(chrom=chrom,label=0,gene="control"); all_rows.append(r)
        w="".join("H" if ch in "GC" else "S" for ch in seq[c-25:c+25])
        pattern_c.update(w[i:i+5] for i in range(len(w)-4))
    # permutation control for abs GC change on this chromosome (sample 500 junctions)
    perm=[]
    for c in rng.sample(centers,min(500,len(centers))):
        win=list(seq[c-51:c+50]); rng.shuffle(win); win="".join(win)
        perm.append(abs(gc(win[51:])-gc(win[:50])))
    print(chrom,"junctions",len(centers),"perm abs GC change",round(statistics.mean(perm),4),flush=True)
    all_rows.append(dict(chrom=chrom,label=-1,perm_abs=statistics.mean(perm)))
rows=[r for r in all_rows if r['label']>=0]
j=[r for r in rows if r['label']==1]; c=[r for r in rows if r['label']==0]
print("\nTOTAL junctions",len(j),"controls",len(c))
for f in ["abs_gc_change","gc_change","gc_win","trans","alt","dwell","max_run"]:
    print(f,"junction",round(statistics.mean(r[f] for r in j),4),"control",round(statistics.mean(r[f] for r in c),4))
for chrom in CHROMS:
    jj=[r for r in j if r['chrom']==chrom]; cc=[r for r in c if r['chrom']==chrom]
    print("chr",chrom,"abs_gc_change",round(statistics.mean(r['abs_gc_change'] for r in jj),4),
          "vs",round(statistics.mean(r['abs_gc_change'] for r in cc),4),"n",len(jj))
tot_j=sum(pattern_j.values()); tot_c=sum(pattern_c.values())
print("top junction patterns",[(k,round(v/tot_j,4)) for k,v in pattern_j.most_common(8)])
print("top control patterns",[(k,round(v/tot_c,4)) for k,v in pattern_c.most_common(8)])
enriched=sorted(((pattern_j[k]/tot_j)/(pattern_c[k]/tot_c),k) for k in pattern_j if pattern_c[k]>1000)[-8:]
print("most enriched junction patterns",[(k,round(v,2)) for v,k in enriched])
# prediction leave-one-chromosome-out
def auc(y,p):
    order=np.argsort(p); ranks=np.empty(len(p)); ranks[order]=np.arange(1,len(p)+1)
    pos=y.sum(); neg=len(y)-pos; return float((ranks[y==1].sum()-pos*(pos+1)/2)/(pos*neg))
def fit_eval(feats):
    aucs=[]
    for chrom in CHROMS:
        tr=[r for r in rows if r['chrom']!=chrom]; te=[r for r in rows if r['chrom']==chrom]
        Xtr=np.array([[r[f] for f in feats] for r in tr],float); ytr=np.array([r['label'] for r in tr],float)
        Xte=np.array([[r[f] for f in feats] for r in te],float); yte=np.array([r['label'] for r in te],float)
        mu,sd=Xtr.mean(0),Xtr.std(0)+1e-9
        Xtr=np.c_[np.ones(len(Xtr)),(Xtr-mu)/sd]; Xte=np.c_[np.ones(len(Xte)),(Xte-mu)/sd]
        w=np.zeros(Xtr.shape[1])
        for _ in range(500):
            p=1/(1+np.exp(-Xtr@w)); w-=0.5*(Xtr.T@(p-ytr)/len(ytr)+0.001*np.r_[0,w[1:]])
        aucs.append(auc(yte,1/(1+np.exp(-Xte@w))))
    return [round(a,3) for a in aucs],round(statistics.mean(aucs),3)
print("LOCO AUC composition",fit_eval(["gc_win","gc_before","gc_after"]))
print("LOCO AUC dynamics",fit_eval(["abs_gc_change","trans","alt","dwell","max_run"]))
print("LOCO AUC combined",fit_eval(["gc_win","gc_before","gc_after","abs_gc_change","trans","alt","dwell","max_run"]))
# bootstrap by gene for abs_gc_change junction-control diff (resample genes)
genes=collections.defaultdict(list)
for r in j: genes[r['gene']].append(r['abs_gc_change'])
gene_vals=[statistics.mean(v) for v in genes.values()]; ctrl_mean=statistics.mean(r['abs_gc_change'] for r in c)
boot=[]
for _ in range(1000):
    boot.append(statistics.mean(rng.choice(gene_vals) for _ in gene_vals)-ctrl_mean)
print("bootstrap by gene diff mean",round(statistics.mean(boot),4),
      "CI95",[round(float(np.percentile(boot,2.5)),4),round(float(np.percentile(boot,97.5)),4)],"genes",len(gene_vals))
json.dump(rows,open("/home/hatch/workspace/grammar-biology-pilot/genes_rows.json","w"))
