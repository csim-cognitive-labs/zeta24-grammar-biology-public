from itertools import product
from collections import Counter
import runpy
old=runpy.run_path('../cg07.py')
T=old['T']
def close(S,edges):
    S=set(S)
    q=list(S)
    while q:
        for j in edges[q.pop()]:
            if j not in S:
                S.add(j)
                q.append(j)
    return S
def core(E):
    S=set(range(16))
    while True:
        U={i for i in S if S&E[i]}
        if S==U:return S
        S=U
def test(f,g):
    def step(p,a):
        x=f[(p//2)*2+a]
        y=g[(p%2)*2+x%2]
        return x//2*2+y//2,x%2,y%2
    P,F,D,X=[[set() for _ in range(16)] for _ in range(4)]
    for p,a,b in product(range(16),range(2),range(2)):
        i,x,y=step(p//4,a)
        j,u,v=step(p%4,b)
        if y==v:
            (P if x==u else F)[p].add(4*i+j)
            (D if a==b else X)[p].add(4*i+j)
    S=set().union(*(F[p] for p in close({0},P)))
    if not S:return 'none'
    U=[d|x for d,x in zip(D,X)]
    if not S&core(U):return 'finite'
    Z=core(D)
    if S&Z:return 0
    dist=[0 if i in Z else 99 for i in range(16)]
    for _ in range(15):
        dist=[min([dist[i]]+[dist[j]+int(j not in D[i]) for j in U[i]]) for i in range(16)]
    k=min(dist[i] for i in S)
    A=close(S,D)
    for n in range(1,17):
        B=close(A.union(*(X[i] for i in A)),D)
        if B&Z:
            assert k==n
            return n
        if B==A:
            assert k==99
            # Classify common edges lying on reachable cycles.
            H=close(S,U)
            viable=core(U)
            if any(D[i]&viable for i in H):gaps["live common"]+=1
            on=any(i in close({j},U) for i in H for j in D[i])
            gaps[('cycle' if on else 'transient' if any(D[i] for i in H) else 'never')]+=1
            return 'infinite'
        A=B
    raise ValueError
gaps=Counter()
c=Counter()
with open('cases.csv','w') as out:
    print('f,g,cost',file=out)
    for i,f in enumerate(T):
        for j,g in enumerate(T):
            r=test(f,g)
            assert ((f,g) in old['free'])==(r not in ('none','finite'))
            assert ((f,g) in old['same'])==(r==0)
            c[r]+=1
            if r not in ('none','finite',0):print(i,j,r,sep=',',file=out)
print(c)
print(gaps)
