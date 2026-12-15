from itertools import product, combinations
from collections import Counter, defaultdict
import json

def check(ok):
    if not ok: raise ValueError("protocol violation")

def width():
    counts=Counter()
    masks=sorted(range(512),key=lambda x:bin(x).count('1'))
    for table in product(range(3),repeat=9):
        fibers=[sum(1<<j for j,t in enumerate(table) if t==v) for v in range(3)]
        best=next(m for m in masks if any((m|b)==511 for b in fibers))
        w=bin(best).count('1')
        check(w==9-max(Counter(table).values()))
        counts[w]+=1
    return counts

def scores():
    raw=defaultdict(set)
    binary=defaultdict(set)
    for a,b,c,d in product(range(-2,3),repeat=4):
        r=(a+c,a+d,b+c,b+d)
        normalized=(0,b-a,c+a,d+a)
        raw[r].add(normalized)
        binary[tuple(x>=0 for x in r)].add(normalized)
    check(all(len(s)==1 for s in raw.values()))
    return dict(raw=len(raw),threshold=len(binary),ambiguous=sum(len(s)>1 for s in binary.values()))

def known():
    yes=0
    for k,e in product(product(range(2),repeat=4),repeat=2):
        pure=all(e[i]!=e[j] or k[i]==k[j] for i,j in combinations(range(4),2))
        exists=any(tuple(d[x] for x in e)==k for d in product(range(2),repeat=2))
        check(pure==exists)
        yes+=int(pure)
    return yes

T=list(product(range(4),repeat=4))
words=list(product(range(2),repeat=3))
def read(f,w):
    s=0
    y=0
    for a in w:
        s,b=divmod(f[2*s+a],2)
        y=2*y+b
    return y
def partitions(p=(0,)):
    if len(p)==4:
        yield p
    else:
        for i in range(max(p)+2): yield from partitions(p+(i,))
parts=sorted(partitions(),key=max)
def minimize(t):
    p=(0,)*4
    while True:
        ids={}
        sig=[tuple((b,p[x]) for x,b in row) for row in t]
        q=tuple(ids.setdefault(s,len(ids)) for s in sig)
        if p==q: break
        p=q
    for z in parts:
        if all(z[i]!=z[j] or all(b==c and z[x]==z[y] for (x,b),(y,c) in zip(t[i],t[j]))
               for i,j in combinations(range(4),2)):
            check(max(z)==max(p))
            return max(z)+1
    raise ValueError()
def cascades():
    maps={f:tuple(read(f,w) for w in words) for f in T}
    count=Counter()
    obs=Counter()
    for f,g in product(T,repeat=2):
        t=[]
        for i,j in product(range(2),repeat=2):
            row=[]
            for a in range(2):
                u,x=divmod(f[2*i+a],2)
                v,y=divmod(g[2*j+x],2)
                row.append((2*u+v,y))
            t.append(row)
        count[minimize(t)]+=1
        im=set(maps[f])
        h=maps[g]
        same=len(set(h[z] for z in im))==len(im)
        check(same==all(h[x]!=h[y] for x,y in combinations(im,2)))
        if len(set(h))==8:
            check(same)
            obs['global']+=1
        elif not same: obs['masked']+=1
        elif len(im)==1: obs['local_singleton']+=1
        else: obs['local_nontrivial']+=1
    check(sum(count.values())==sum(obs.values())==65536)
    return count,obs
if __name__=='__main__':
    c,o=cascades()
    print(json.dumps(dict(CG03=width(),CG04=scores(),CG05=c,CG06=known(),CG07=o),sort_keys=True,indent=2))
