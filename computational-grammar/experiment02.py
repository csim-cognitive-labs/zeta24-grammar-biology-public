"""Finite labelled Mealy systems. Python 3.9+. No external data."""
from itertools import product
from collections import Counter,deque
import json
A=range(2)
tables=list(product(range(4),repeat=4))
states=list(product(tables,A))
def transition(p,a):
    f,s=p
    v=f[2*s+a]
    return (f,v//2),v%2
def distinguish(p,q):
    todo=deque([(p,q,0)])
    seen={(p,q)}
    while todo:
        x,y,d=todo.popleft()
        for a in A:
            xx,b=transition(x,a)
            yy,c=transition(y,a)
            if b!=c: return d+1
            if (xx,yy) not in seen:
                seen.add((xx,yy))
                todo.append((xx,yy,d+1))
    return 0
def check(b):
    if not b: raise ValueError('inconsistent result')
def partition():
    part=dict.fromkeys(states,0)
    while True:
        ids={}
        new={}
        for p in states:
            key=tuple((b,part[q]) for q,b in (transition(p,a) for a in A))
            new[p]=ids.setdefault(key,len(ids))
        if new==part: return new
        part=new
def project(p,reader):
    f,s=p
    return tuple(2*(v//2)+reader[v%2] for v in f),s
part=partition()
counts=Counter()
sep=Counter()
masked=Counter()
for p,q in product(states,repeat=2):
    d=distinguish(p,q)
    check((not d)==(part[p]==part[q]))
    sep[d]+=1
    counts['same_initialized']+=int(p==q)
    counts['distinct_tables_same_future']+=int(p[0]!=q[0] and not d)
    if p[1]==q[1] and p[0]!=q[0]:
        counts['same_entry_distinct_tables']+=1
        counts['same_entry_distinct_tables_equivalent']+=int(not d)
        counts['same_entry_delayed']+=int(d>1)
    if d:
        for reader in product(A,repeat=2):
            k=distinguish(project(p,reader),project(q,reader))
            check(k==(d if reader[0]!=reader[1] else 0))
            masked[str(reader)]+=int(k==0)
one=sum(part[f,0]==part[f,1] for f in tables)
check(sum(sep.values())==512**2)
print(json.dumps(dict(counts=counts,shortest_length_zero_means_equivalent=sep,
    masked_by_reader=masked,distinct_futures=len(set(part.values())),
    min_one_state=one,min_two_states=len(tables)-one),indent=2,sort_keys=True))
