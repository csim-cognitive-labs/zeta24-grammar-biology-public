"""Exploratory extension, synchronized self-product, all finite word lengths."""
from experiments07 import T,read,words,check
from collections import Counter,deque
from itertools import product
import json

def separator(f,g):
    # Before the first unequal upstream symbol the downstream state is shared.
    todo=deque([(0,0,0,0)])
    seen={(0,0,0)}
    while todo:
        i,j,r,d=todo.popleft()
        for a,b in product(range(2),repeat=2):
            u,x=divmod(f[2*i+a],2)
            v,y=divmod(f[2*j+b],2)
            s,z=divmod(g[2*r+x],2)
            t,w=divmod(g[2*r+y],2)
            if z!=w: continue
            if x!=y: return d+1
            check(s==t)
            if (u,v,s) not in seen:
                seen.add((u,v,s))
                todo.append((u,v,s,d+1))
    return 0
identity=(0,1,2,3)
constant=(0,0,0,0)
maps={f:tuple(read(f,w) for w in words) for f in T}
global_ok={g:not separator(identity,g) for g in T}
# With a constant reader every upstream difference is masked.
nontriv={f:bool(separator(f,constant)) for f in T}
layers=[{f:tuple(read(f,w) for w in product(range(2),repeat=k)) for f in T} for k in range(1,6)]
miss=Counter()
c=Counter()
lengths=Counter()
for f,g in product(T,repeat=2):
    d=separator(f,g)
    im=set(maps[f])
    failed=len({maps[g][x] for x in im})<len(im)
    check(not failed or 1<=d<=3)
    brute=next((k for k,L in enumerate(layers,1) if len(set(L[f]))>len({L[g][x] for x in L[f]})),0)
    check(brute==d)
    if d and not failed: miss[d]+=1
    if d:
        check(not global_ok[g])
        lengths[d]+=1
        c['masked']+=1
    elif global_ok[g]: c['global']+=1
    elif nontriv[f]: c['local_nontrivial']+=1
    else: c['local_one_per_length']+=1
check(sum(c.values())==65536)
print(json.dumps(dict(missed_at_exactly_three=miss,classes=c,shortest_masked_prefix=lengths),indent=2,sort_keys=True))
