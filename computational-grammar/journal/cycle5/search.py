from itertools import product
from collections import Counter
import random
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
    S=set(range(len(E)))
    while True:
        U={i for i in S if S&E[i]}
        if S==U:return S
        S=U
def test(f,g):
    m=len(g)//2
    h=len(f)//2*m
    N=h*h
    def step(p,a):
        x=f[(p//m)*2+a]
        y=g[(p%m)*2+x%2]
        return x//2*m+y//2,x%2,y%2
    P,F,D,X=[[set() for _ in range(N)] for _ in range(4)]
    for p,a,b in product(range(N),range(2),range(2)):
        i,x,y=step(p//h,a)
        j,u,v=step(p%h,b)
        if y==v:
            (P if x==u else F)[p].add(h*i+j)
            (D if a==b else X)[p].add(h*i+j)
    S=set().union(*(F[p] for p in close({0},P)))
    if not S:return 'none'
    U=[d|x for d,x in zip(D,X)]
    if not S&core(U):return 'finite'
    Z=core(D)
    if S&Z:return 0
    dist=[0 if i in Z else 99 for i in range(N)]
    for _ in range(N-1):
        dist=[min([dist[i]]+[dist[j]+int(j not in D[i]) for j in U[i]]) for i in range(N)]
    k=min(dist[i] for i in S)
    A=close(S,D)
    A0=A
    for n in range(1,N+1):
        B=close(A.union(*(X[i] for i in A)),D)
        if B&Z:
            assert k==n
            if n>1:print("first",sorted(S),"zero",sorted(A0),"one",sorted(A),"hit",sorted(B&Z))
            return n
        if B==A:
            assert k==99
            return 'infinite'
        A=B
    raise AssertionError
if __name__=="__main__":
    rng=random.Random(20261215)
    for i in range(100000):
        a,b=[(2,3),(3,2),(3,3)][i%3]
        f,g=[tuple(rng.randrange(2*n) for _ in range(2*n)) for n in (a,b)]
        k=test(f,g)
        if isinstance(k,int) and k>1:
            print(i+1,f,g,k)
            break
    else: raise AssertionError
