"""Exploratory extension after H4. Enumerate all onto binary encodings."""
from itertools import product
from collections import Counter
import json
from enumerate import require
S,A=range(3),range(2)
c=Counter()
for f in product(S,repeat=6):
    for e in product(A,repeat=3):
        if len(set(e))<2: continue
        p={(s,a):e[f[2*s+a]] for s in S for a in A}
        candidates=[g for g in product(A,repeat=4)
                    if all(g[2*e[s]+a]==p[s,a] for s,a in p)]
        stable=all(e[s]!=e[r] or p[s,a]==p[r,a] for s,r,a in product(S,S,A))
        nested=all(not all(any(p[s,a]==t and p[s,1-a]!=t for s in S)
                           for a in A) for t in A)
        blocked=any(sum(g)==2 and g[0]==g[3] for g in candidates)
        possible=bool(candidates) and not blocked
        require(possible==(stable and nested),f,e)
        c['unstable' if not stable else 'direct' if possible else 'stable_hidden']+=1
print(json.dumps(c,sort_keys=True,indent=2))
