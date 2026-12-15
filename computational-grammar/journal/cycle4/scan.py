from itertools import product,combinations,permutations
from collections import Counter
import json
B=range(2)
def words(n):return list(product(B,repeat=n))
T=words(4)
M=list(product(range(4),repeat=4))
R={}
def add(i,*v):R[f'CG{i:02}']=v
def step(f,s,w):
 o=()
 for a in w:
    s,b=divmod(f[2*s+a],2)
    o+=b,
 return o,s
def reach(f,s):
 S={s}
 for _ in range(len(f)//2):S|={f[2*i+a]//2 for i in S for a in B}
 return S
def split(f,i,j):
 seen={(i,j)}
 q=[(i,j,1)]
 for u,v,d in q:
    for a in B:
        x,y=f[2*u+a],f[2*v+a]
        if x%2!=y%2:return d
        p=x//2,y//2
        if p not in seen:seen.add(p);q.append((*p,d+1))
 return 0
def colors(f):
 c=[0]*(len(f)//2)
 for _ in c:
    z=[tuple((v%2,c[v//2]) for v in f[i:i+2]) for i in range(0,len(f),2)]
    c=list(map(z.index,z))
 return c
a=Counter();b=Counter()
for f in product(range(6),repeat=6):
 c=colors(f)
 for i,j in combinations(range(3),2):
    d=split(f,i,j)
    assert (d==0)==(c[i]==c[j])
    a[d]+=1
 for i,v in enumerate(f):
    if v%2==0 and v//2!=i//2:b[split(f,i//2,v//2)]+=1
add(2,a);add(25,b)
rect={sum(1<<(3*i+j) for i in range(3) for j in range(3) if x[i] and y[j]) for x in words(3) for y in words(3)}
D={0:0}
for k in range(1,4):
 for x in list(D):
    for y in rect:D.setdefault(x|y,k)
assert len(D)==512
cost=Counter();diam=Counter()
for m in range(512):
 # Maximal rectangles alone suffice by extension
 A=[x for x in rect if x&m==x]
 A=[x for x in A if not any(x!=y and x|y==y for y in A)]
 assert next(k for k in range(4) if any(__import__('functools').reduce(int.__or__,t,0)==m for t in combinations(A,k)))==D[m]
 cost[m.bit_count()-D[m]]+=1
 d=[[0 if i==j else 99 for j in range(6)] for i in range(6)]
 for i,j in product(range(3),repeat=2):
    if m>>(3*i+j)&1:d[i][3+j]=d[3+j][i]=1
 for k,i,j in product(range(6),repeat=3):d[i][j]=min(d[i][j],d[i][k]+d[k][j])
 # +/- distance attain the diameter for zero measured differences
 for i,j in product(range(6),repeat=2):
    if d[i][j]==1:assert abs(d[0][i]-d[0][j])<=1
 diam[2*max(d[0]) if 99 not in d[0] else -1]+=1
add(3,cost);add(4,diam)
sizes=[Counter() for _ in range(4)]
for f,g in product(M,repeat=2):
 t=tuple((u//2)*4+g[2*j+u%2] for i,j in product(B,repeat=2) for u in f[2*i:2*i+2])
 c=colors(t)
 for s in range(4):
    S=reach(t,s)
    for i,j in combinations(S,2):assert (c[i]!=c[j])==bool(split(t,i,j))
    sizes[s][len({c[i] for i in S})]+=1
add(5,*sizes)
def ok(x,y):return len(set(zip(x,y)))==len(set(x))
depth=Counter()
for w in words(16):
 d=next(k for k in range(5) if w==w[:2**k]*(16>>k))
 for k in range(d):assert any(w[i]!=w[i%(2**k)] for i in range(16))
 depth[d]+=1
add(6,depth)
add(8,*[sum(ok(x,y) for y in T) for x in [range(4),(0,1,1,2),(0,1,1,1)]])
add(9,sum(any(v[i] and x[i]!=y[i] for i in range(4)) for v,x,y in product(T,repeat=3)))
add(10,*[sum(ok(tuple(zip(code,[w[1:1+k] for w in words(3)])),[w[0] for w in words(3)]) for code in words(8)) for k in range(3)])
groups=Counter()
for a,b,c,d in product(range(-1,2),repeat=4):
 assert (a+d==b+c)==(d==c+b-a)
 if a+d==b+c:groups[str(tuple(v>=0 for v in (a,b,c,d)))]+=1
add(11,sum(groups.values()),len(groups),max(groups.values()))
parts={tuple(v.index(x) for x in v) for v in M}
assert len(parts)==15
add(12,Counter(min(len(set(p)) for p in parts if all(not {1,2}<={a[i] for i in range(4) if p[i]==k} for k in set(p))) for a in product((1,2,3),repeat=4)))
add(13,sum(ok(x,t) and ok(y,t) and not ok(y,x) for x,y,t in product(T,repeat=3)))
add(14,Counter(split(f+tuple(v+4 for v in g),0,2) for f,g in combinations(M,2)))
add(15,Counter(str((x!=z or y!=w,x!=y or z!=w)) for x,y,z,w in M))
add(16,[sum(all(f[i]==g[i] for i in q) for f,g in combinations(words(2),2)) for q in [(),(0,),(1,),(0,1)]])
hist=Counter()
for f in M:
 S={0};seen=[]
 while S not in seen:
    seen.append(S);S={f[2*i+a]//2 for i in S for a in B}
 hist['fixed' if not split(f,0,1) or len(reach(f,0))==1 else 'content' if {0,1} in seen else 'duration']+=1
add(17,hist)
add(18,{k:len({w[:k] for w in words(8)}) for k in range(9)})
changes=Counter()
for f in T:
 for g in T:
    for s,a in product(B,repeat=2):
        j=g[2*s+a]
        if j!=s:
            changes['trigger' if f[2*s+a]!=f[2*j+a] else 'next' if f[2*s+1-a]!=f[2*j+1-a] else 'same']+=1
add(19,changes)
add(20,[len({len({step(f,0,w)[0] for w in words(n)}) for f in M}) for n in range(1,11)])
add(21,Counter('inverse' if (b-a)*(d-c)<0 else 'stable' if b-a==d-c else 'modulated' for a,b,c,d in T))
add(22,*[Counter(int(v//2!=i//2) for f in M for i,v in enumerate(f) if not v%2 and i//2 in reach(f,s)) for s in B])
add(23,Counter(str((a,a*b)) for a,b in product(B,repeat=2)))
add(24,*[sum(all(len(set(zip(*q)))==4 for q in combinations(p,n-1)) for p in product(T,repeat=n)) for n in (2,3)])
add(26,*[sum(len({fn(a,b) for b in range(4)})>1 for a in range(4)) for fn in (lambda a,b:a>=2,lambda a,b:a>b,lambda a,b:(a>b)-(a<b))])
add(27,*[len({tuple(a*b for a,b in zip(x,y))+(x if k else ())+(y if k==2 else ()) for x,y in product(T,repeat=2)}) for k in range(3)])
seg=Counter();order=Counter();pause=Counter()
for f in M:
 S=reach(f,0)
 for n in range(1,5):
    classes={}
    for w in words(n):classes.setdefault(tuple(step(f,s,w) for s in sorted(S)),[]).append(w)
    for G in classes.values():
        if len(G)>1:
            seg['groups']+=1
            for s,z in product(S,words(3)):
                assert len({step(f,s,w+z) for w in G})==1
            for name,fn in [('parity',lambda w:sum(w)%2),('last',lambda w:w[-1])]:
                seg[name]+=int(len(set(map(fn,G)))>1)
 for s in S:
    o,i=step(f,s,(0,1));p,j=step(f,s,(1,0))
    order[str((o!=p,bool(split(f,i,j))))]+=1
 for h in words(2):
    def effect(a,b):
        s=step(f,0,(a,))[1];V=set()
        for k in range(5):V.add(f[2*s+b]%2);s=h[s]
        return len(V)>1
    pause[str(h)]+=int(any(effect(a,b) for a,b in product(B,repeat=2)))
assert not pause['(0, 1)']
add(28,seg['groups'])
def coh(x,y):return sum(a*b for a,b in zip(x,y))
def rot(x,k):return x[k:]+x[:k]
align=phase=0
for x,y in product(T,repeat=2):
 align+=len({coh(x,z) for z in permutations(y)})>1
 phase+=len({coh(x,rot(y,k)) for k in range(4)})>1
 for k in range(4):assert coh(rot(x,k),rot(y,k))==coh(x,y) and sum(rot(y,k))==sum(y)
add(29,align);add(30,order);add(31,pause)
active={2,3}
closed=lambda f: all(f[i] in active for i in active)
add(32,sum(map(closed,M)),sum(closed(f) and closed(g) for f,g in product(M,repeat=2)))
loop=Counter()
for f,g in product(M,repeat=2):
 def responses(a,b):
    s,x=divmod(f[a],2);y=g[x]%2
    return tuple(f[2*s+(b^z)]%2 for z in (y,0,1))
 V=list(responses(a,b) for a,b in product(B,repeat=2))
 loop[str((any(x!=y for x,y,z in V),any(y!=z for x,y,z in V)))]+=1
add(33,loop)
shared=[(x,x) for x in B]
linked=[(x,y) for x,y in product(B,repeat=2) if x==y]
assert shared==linked
add(34,shared,[(x,1-x) for x in B])
add(35,seg)
add(36,phase)
# common x, relay via observed y=x, indirect via latent z=y
def trace(x,y):return (x,y,y,y,x)
assert all(len(set(trace(x,x)[2:]))==1 for x in B)
add(37,[trace(x,1-x) for x in B])
def energy(r):
 out=[]
 for _ in range(2):
    out.append(int(r>0));r-=out[-1]
 return out
add(23,R['CG23'][0],energy(1),energy(2))
assert len(R)==35
# Reconcile free default with the original cost convention.
gain=Counter(min(m.bit_count(),9-m.bit_count())-min(D[m],D[511-m]) for m in D)
assert gain=={0:68,1:252,2:174,3:18}
add(3,gain,cost)
add(9,R['CG09'][0],Counter('empty' if not z else 'full' if all(z) else 'none' if not any(z) else 'partial' for v,w,x,y in product(T,repeat=4) for z in [[x[i]==y[i] for i in range(4) if v[i] and w[i]]]))
for mask in words(8):
 assert len({tuple(a for a,b in zip(w,mask) if b) for w in words(8)})==2**sum(mask)
for f in M:
 c=colors(f)
 assert bool(split(f,0,1))==(c[0]!=c[1])
def mechanisms(x,force=None):
 y=x if force is None else force
 z=y
 return ((y,y),(y,z),(y,x))
assert all(len(set(mechanisms(x)))==1 and len(set(mechanisms(x,1-x)))==2 for x in B)
with open('results.json','w') as fp:json.dump(dict(sorted(R.items())),fp,indent=2)
