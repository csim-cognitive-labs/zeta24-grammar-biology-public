import gzip, collections, statistics, random, re
seq="".join(l.strip() for l in open("/tmp/chr21.fa") if not l.startswith(">")).upper()
print("chr21 length",len(seq))
exons=[]
with gzip.open("/tmp/gencode.gtf.gz","rt") as f:
    for line in f:
        if line.startswith("#"): continue
        p=line.rstrip("\n").split("\t")
        if len(p)<9 or p[0]!="chr21" or p[2]!="exon": continue
        if 'gene_type "protein_coding"' not in p[8]: continue
        exons.append((int(p[3]),int(p[4]),p[6]))
exons=sorted(set(exons))
print("protein-coding exons chr21",len(exons))
# junctions: exon boundaries (donor/acceptor depending strand, use both boundaries)
bounds=sorted(set([s for s,e,st in exons]+[e for s,e,st in exons]))
def gc(s): return (s.count("G")+s.count("C"))/max(1,len(s))
def window_stats(center):
    before=seq[center-51:center-1]; after=seq[center:center+50]
    return gc(after)-gc(before), gc(before), gc(after)
changes=[window_stats(b)[0] for b in bounds if 60<b<len(seq)-60]
rng=random.Random(0)
controls=[]
exon_set=set()
for s,e,st in exons: exon_set.update(range(s,e+1,50))
for _ in range(len(changes)):
    c=rng.randrange(1000,len(seq)-1000); controls.append(window_stats(c)[0])
print("junction GC change mean",round(statistics.mean(changes),4),"abs mean",round(statistics.mean(abs(x) for x in changes),4),"n",len(changes))
print("control GC change mean",round(statistics.mean(controls),4),"abs mean",round(statistics.mean(abs(x) for x in controls),4))
# donor/acceptor motifs: intron starts GT, ends AG on + strand; reverse complement on -
comp=str.maketrans("ACGT","TGCA")
def rc(s): return s.translate(comp)[::-1]
donor=collections.Counter(); acceptor=collections.Counter()
# reconstruct transcripts roughly: exons grouped by strand sorted, introns between consecutive exons of same gene not available; use boundary dinucleotides
for s,e,st in exons:
    if st=="+":
        donor[seq[e:e+2]]+=1; acceptor[seq[s-3:s-1]]+=1
    else:
        donor[rc(seq[s-3:s-1])]+=1; acceptor[rc(seq[e:e+2])]+=1
print("donor dinucleotides",donor.most_common(5))
print("acceptor dinucleotides",acceptor.most_common(5))
# transition patterns: states GC=H, AT=S, around junctions vs control
def state(ch): return "H" if ch in "GC" else "S"
def patterns(centers,k=5):
    c=collections.Counter()
    for center in centers:
        w="".join(state(ch) for ch in seq[center-25:center+25])
        c.update(w[i:i+k] for i in range(len(w)-k+1))
    tot=sum(c.values()); return {k2:round(v/tot,4) for k2,v in c.most_common(8)}
print("junction patterns",patterns([b for b in bounds if 60<b<len(seq)-60]))
print("control patterns",patterns([rng.randrange(1000,len(seq)-1000) for _ in range(len(bounds))]))
# exon length dwell
lens=[e-s+1 for s,e,st in exons]
print("exon length mean",round(statistics.mean(lens),1),"median",statistics.median(lens))
