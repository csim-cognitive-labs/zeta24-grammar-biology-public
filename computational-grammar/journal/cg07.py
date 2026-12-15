from itertools import product,combinations
from collections import Counter,defaultdict
import json
B=range(2)
P=list(product(B,repeat=2))
def close(seed,edges):
    seen=set(seed)
    q=list(seed)
    while q:
        for x in edges(q.pop()):
            if x not in seen:
                seen.add(x)
                q.append(x)
    return seen

T=list(product(range(4),repeat=4))
def check(x):
    if not x: raise ValueError("control")
def run(common):
    delay=Counter()
    persistent=set()
    for f,g in product(T,repeat=2):
        # Product index 2*upstream + downstream, record both emitted symbols.
        t=[]
        for i,j in P:
            row=[]
            for a in B:
                u,x=divmod(f[2*i+a],2);v,y=divmod(g[2*j+x],2)
                row.append((2*u+v,x,y))
            t.append(row)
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
            return {(u,v) for (u,x,y),(v,z,w) in (zip(t[i],t[j]) if common else product(t[i],t[j])) if y==w}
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
        if indefinite: persistent.add((f,g))
    print(common,delay)
    return persistent
free=run(False)
same=run(True)
check(len(free)==29568 and same<=free)
print("lost",len(free-same))
