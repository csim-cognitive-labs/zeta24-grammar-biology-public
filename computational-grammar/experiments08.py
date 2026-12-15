from itertools import product
from fractions import Fraction
from collections import Counter,deque
from experiments07 import T,read,check
import json

def rank(rows):
    basis={}
    for row in rows:
        a=list(map(Fraction,row))
        for i in range(len(a)):
            if not a[i]: continue
            if i not in basis:
                basis[i]=[x/a[i] for x in a]
                break
            a=[x-a[i]*y for x,y in zip(a,basis[i])]
    return len(basis)
def masks():
    count=Counter()
    for b in product(range(2),repeat=9):
        edges=[(i//3,3+i%3) for i,x in enumerate(b) if x]
        seen={0}
        for _ in range(5):
            for i,j in edges:
                if i in seen or j in seen: seen.update([i,j])
        r=rank([[int(k in e) for k in range(1,6)] for e in edges])
        check((r==5)==(len(seen)==6))
        if r==5: count[sum(b)]+=1
    return count

def collision(f,g):
    q=deque([(0,0,1)])
    seen={(0,0)}
    while q:
        i,j,d=q.popleft()
        if f[2*i]%2==f[2*i+1]%2 and g[2*j]%2==g[2*j+1]%2: return d
        for a in range(2):
            pair=f[2*i+a]//2,g[2*j+a]//2
            if pair not in seen:
                seen.add(pair)
                q.append((*pair,d+1))
    return 0
def joint():
    layers=[{f:tuple(read(f,w) for w in product(range(2),repeat=k)) for f in T} for k in range(1,5)]
    solo={f:not collision(f,f) for f in T}
    counts=Counter()
    for f,g in product(T,repeat=2):
        d=collision(f,g)
        brute=next((k for k,L in enumerate(layers,1) if len(set(zip(L[f],L[g])))<2**k),0)
        check(d==brute)
        if d: counts['collision_'+str(d)]+=1
        else: counts[['joint_only','one_solo','both_solo'][solo[f]+solo[g]]]+=1
    check(sum(counts.values())==65536)
    return counts
print(json.dumps(dict(connected_by_edge_count=masks(),joint=joint()),indent=2,sort_keys=True))
