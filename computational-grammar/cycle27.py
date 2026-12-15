"""Finite abstract challenges. Standard library only. Run from this directory."""
from itertools import product,combinations
from collections import Counter,defaultdict
import json
from experiments07 import T,check,read
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from experiments08 import rank,collision
B=range(2)
P=list(product(B,repeat=2))
F=list(product(B,repeat=4))
R={}
def add(i,**kw):
    R['CG%02d'%i]=kw
def close(seed,edges):
    seen=set(seed)
    q=list(seed)
    while q:
        for x in edges(q.pop()):
            if x not in seen:
                seen.add(x)
                q.append(x)
    return seen

def colors(t):
    p=[0]*len(t)
    while True:
        ids={}
        sig=[tuple((v,p[u]) for u,v in row) for row in t]
        q=[ids.setdefault(s,len(ids)) for s in sig]
        if q==p: return p
        p=q

def core():
    freedom=Counter()
    for mask in range(512):
        edges=[(j//3,3+j%3) for j in range(9) if mask>>j&1]
        adj=[set() for _ in range(6)]
        for x,y in edges: adj[x].add(y);adj[y].add(x)
        unseen=set(range(6)); k=0
        while unseen:
            unseen-=close([min(unseen)],lambda u:adj[u])
            k+=1
        check(5-rank([[int(j in e) for j in range(1,6)] for e in edges])==k-1)
        freedom[k-1]+=1
    add(4,free_offsets=freedom)
    delay=Counter(); sizes=Counter(); jointly=0
    solo={f:not collision(f,f) for f in T}
    for f,g in product(T,repeat=2):
        jointly+=int(not solo[f] and not solo[g] and not collision(f,g))
        # Product index 2*upstream + downstream, record both emitted symbols.
        t=[]
        for i,j in P:
            row=[]
            for a in B:
                u,x=divmod(f[2*i+a],2);v,y=divmod(g[2*j+x],2)
                row.append((2*u+v,x,y))
            t.append(row)
        reach=close([0],lambda u:[v for v,x,y in t[u]])
        c=colors([[(v,y) for v,x,y in row] for row in t])
        sizes[str(len(reach))+'->'+str(len({c[u] for u in reach}))]+=1
        first=set()
        def before(p):
            i,j=p
            for (u,x,y),(v,z,w) in product(t[i],t[j]):
                if y==w:
                    if x==z: yield (u,v)
                    else: first.add((u,v))
        close([(0,0)],before)
        if not first:
            delay['faithful']+=1
            continue
        def after(p):
            i,j=p
            return {(u,v) for (u,x,y),(v,z,w) in product(t[i],t[j]) if y==w}
        graph={p:after(p) for p in close(first,after)}
        active=set();done=set()
        def cycle(p):
            if p in active: return True
            if p in done: return False
            active.add(p)
            if any(cycle(q) for q in graph[p]): return True
            active.remove(p);done.add(p)
            return False
        indefinite=any(cycle(p) for p in first)
        live=first
        for d in range(1,17):
            live=set().union(*(graph[p] for p in live))
            if not live: break
        check(indefinite==bool(live))
        delay['infinite_witness' if indefinite else 'resolved_by_'+str(d)]+=1
    check(delay['faithful']==32848 and sum(delay.values())==sum(sizes.values())==65536)
    add(7,classes=delay);add(5,reachable_to_minimal=sizes)
    check(jointly==1248)
    add(8,neither_solo_but_joint=jointly)
core()
def direct(n):
    cert={}
    for m in range(1<<(n*n)):
        cols=[{i for i in range(n) if m>>(i*n+j)&1} for j in range(n)]
        w=list(map(len,cols))
        cut=[1+max([-1]+[w[j] for j in range(n) if i not in cols[j]]) for i in range(n)]
        hit=all((w[j]>=cut[i])==(i in cols[j]) for i,j in product(range(n),repeat=2))
        bad=next(([j,k,min(a-b),min(b-a)] for j,a in enumerate(cols)
                  for k,b in enumerate(cols) if a-b and b-a),None)
        check(hit==(bad is None))
        cert[m]=dict(weights=w,cuts=cut) if hit else dict(cross=bad)
    return cert
cert=direct(3)
add(1,direct=sum('weights' in a for a in cert.values()),masks=len(cert))
add(11,direct=sum('weights' in a for a in direct(2).values()),masks=16)
rect={sum(1<<(i*3+j) for i,j in product(range(3),repeat=2) if a>>i&1 and b>>j&1)
      for a,b in product(range(1,8),repeat=2)}
cost=[0]+[10]*511
for m in range(1,512):
    # A rectangle must remain inside the target, but overlaps are allowed.
    valid=[r for r in rect if r&m==r]
    cost[m]=next(k for k in range(1,4) if any(__import__('functools').reduce(int.__or__,rs)==m
                       for rs in combinations(valid,k)))
saving=Counter(min(bin(m).count('1'),9-bin(m).count('1'))-min(cost[m],cost[511-m]) for m in range(512))
check(min(saving)>=0)
add(3,savings=saving)
add(6,last_sufficient=sum(a==c and b==d for a,b,c,d in F))
d=Counter()
for x,y in product(range(16),repeat=2):
    d['empty_sender' if x==0 else 'none' if not x&y else 'full' if x&y==x else 'partial']+=1
add(9,reception=d)
def recover(e,k):
    return any(tuple(h[z] for z in e)==k for h in P)
add(10,by_sender_payload=Counter(str(int(recover(e,(0,0,1,1))))+str(int(recover(e,(0,1,0,1)))) for e in F))
good=0
for rules,e in product(product(range(1,4),repeat=4),F):
    ok=any(all(rules[i]>>h[e[i]]&1 for i in range(4)) for h in P)
    check(ok==all(any(all(rules[i]>>a&1 for i in range(4) if e[i]==b) for a in B) for b in B))
    good+=ok
add(12,feasible=good,total=1296)
add(13,directions=Counter(int(recover(e,k))+int(recover(k,e)) for e,k in product(F,repeat=2)))
# simultaneous refinement over the disjoint union of all tables
rows=[[(2*i+v//2,v%2) for v in f[2*s:2*s+2]] for i,f in enumerate(T) for s in B]
cl=colors(rows)
groups=defaultdict(set)
sil=chg=memory=merge=history=0
for i,f in enumerate(T):
    groups[tuple(read(f,w) for w in P)].add(cl[2*i])
    same=cl[2*i]==cl[2*i+1]
    check(same==all(f[a]%2==f[a+2]%2 for a in B))
    merge+=same
    history+=not same and any(v>=2 for v in f[:2])
    for s,a in P:
        u,y=divmod(f[2*s+a],2)
        sil+=y==0
        chg+=y==0 and s!=u
        memory+=y==0 and s!=u and not same
add(2,merged=merge,total=256)
add(14,groups=len(groups),split=sum(len(v)>1 for v in groups.values()),future_classes=len(set(cl[::2])))
add(17,history_matters=history,total=256)
add(22,silent=sil,changed=chg)
add(25,silent_changed=chg,distinct_future=memory)
gens=list(product(P,repeat=4))
add(15,specialized=sum(g[0]!=g[1] for g in gens),total=len(gens))
add(16,visible=sum(g[0][0]!=g[1][0] for g in gens),hidden=sum(g[0]!=g[1] and g[0][0]==g[1][0] for g in gens))
add(18,group_sizes=Counter(Counter(tuple(h[0] for h in g) for g in gens).values()))
s=Counter()
for rules,trans,(i,a) in product(product(P,repeat=2),F,P):
    j=trans[2*i+a]
    if j!=i:
        s['identical_rules' if rules[i]==rules[j] else 'immediate' if rules[i][a]!=rules[j][a] else 'other_letter']+=1
add(19,switch=s)
def emitted(f,w):
    s=0
    out=[]
    for a in w:
        s,y=divmod(f[2*s+a],2)
        out.append(y)
    return tuple(out)
sizes={len(emitted(f,(0,)*k)) for k in range(9) for f in T}
check(sizes==set(range(9)))
add(20,distinct_lengths=sorted(sizes))
add(21,context_input=Counter(str(int((a,b)!=(c,d)))+str(int((a,c)!=(b,d))) for a,b,c,d in F))
modes=Counter()
lookup=Counter()
for e,p in product(F,repeat=2):
    out=tuple(a&b for a,b in zip(e,p))
    lookup[out]+=1
    for a,b in zip(e,p):
        if not (a&b): modes['recognized_blocked' if a else 'unrecognized']+=1
add(23,silences=modes)
add(24,joint=sum(len(set(zip(e,p)))==4 for e,p in product(F,repeat=2)),total=256)
add(26,variable=sum(len({i>j for j in range(4)})>1 for i in range(4)),total=4)
add(27,direct_tables=len(lookup),factorizations_per_table=Counter(lookup.values()))
check(len(R)==27)
for name,data in [('results27',R),('certificates27',cert)]:
    with open(name+'.json','w') as stream: print(json.dumps(data,sort_keys=True,indent=2),file=stream)
