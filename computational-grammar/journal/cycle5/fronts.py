from itertools import product
from collections import Counter
T=list(product(range(4),repeat=4))
def read(f,s,w):
 o=()
 for a in w:
    s,b=divmod(f[2*s+a],2)
    o+=b,
 return o,s
def memory(f,s):
 o,i=read(f,s,(0,1));p,j=read(f,s,(1,0))
 if o!=p or i==j:return 0
 for n in range(1,len(f)//2):
    if any(read(f,i,w)[0]!=read(f,j,w)[0] for w in product(range(2),repeat=n)):return n
 return 0
def reach(f):
 S={0}
 for _ in range(len(f)//2):S|={f[2*i+a]//2 for i in S for a in range(2)}
 return S
for n in (2,3):
 c=Counter(memory(f,s) for f in product(range(2*n),repeat=2*n) for s in reach(f))
 print(n,c)
 if n==2:assert c[1]==24
groups=Counter()
for f in T:
 for n in range(1,5):
    G={}
    for w in product(range(2),repeat=n):
        G.setdefault(tuple(read(f,s,w) for s in sorted(reach(f))),[]).append(w)
    for W in G.values():
        if len(W)>1:groups[len({(sum(w)%2,w[-1]) for w in W})]+=1
assert sum(groups.values())==604
print(groups)
def delay(f,g):
 q=[(0,0,0,0,0)]
 seen={(0,0,0,0)}
 for s,t,r,b,d in q:
    for a in range(2):
        u,x=divmod(f[2*s+(a^b)],2)
        v,y=divmod(g[2*t+x],2)
        w,z=divmod(f[2*r+a],2)
        if x!=z:return d+1
        h=(u,v,w,y)
        if h not in seen:seen.add(h);q.append((*h,d+1))
 return 0
c=Counter(delay(f,g) for f,g in product(T,repeat=2))
assert c[2]==25600
print(c)
