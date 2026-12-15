"""Exact exhaustive tests, Python >= 3.9, no third-party library."""
import json
from itertools import product

def require(test, *context):
    if not test:
        raise ValueError(context)

def experiment(n,k):
    S,A=range(n),range(k)
    pairs=list(product(S,A))
    count=flat=words=stable=labels=edges=0
    for f in product(S,repeat=n*k):
        count+=1
        def step(s,a):
            return f[s*k+a]
        direct=True
        for t in S:
            supports=[{s for s in S if step(s,a)==t} for a in A]
            cross=any(u-v and v-u for u in supports for v in supports)
            weights=list(map(len,supports))
            threshold=[1+max([-1]+[weights[a] for a in A if s not in supports[a]]) for s in S]
            correct=all((weights[a]>=threshold[s])==(step(s,a)==t) for s,a in pairs)
            require(correct== (not cross), f,t)
            direct &= correct
        flat+=direct
        def forward(x,a):
            h=[int(x[u]+int(a==b)>=2) for u,b in pairs]
            return tuple(int(any(z and y==t for z,y in zip(h,f))) for t in S)
        code=[tuple(int(s==t) for t in S) for s in S]
        for s,a in pairs:
            require(forward(code[s],a)==code[step(s,a)],f,s,a)
            edges+=1
        if n*k<=6:
            def visit(x,s,d):
                nonlocal words
                require(x==code[s],f,s,d)
                words+=1
                if d:
                    for a in A:
                        visit(forward(x,a),step(s,a),d-1)
            for s in S:
                visit(code[s],s,4)
        if (n,k)==(3,2):
            for e in product(range(2),repeat=n):
                labels+=1
                ok=all(e[s]!=e[r] or e[step(s,a)]==e[step(r,a)]
                       for s,r,a in product(S,S,A))
                g={(e[s],a):e[step(s,a)] for s,a in pairs}
                require(ok==all(g[e[s],a]==e[step(s,a)] for s,a in pairs),f,e)
                stable+=ok
    require(count==n**(n*k))
    return dict(n=n,k=k,tables=count,single_layer=flat,obstructed=count-flat,
                hidden_layer_edges=edges,word_checks=words,label_maps=labels,stable=stable)

if __name__=='__main__':
    print(json.dumps([experiment(*p) for p in [(2,2),(3,2),(2,3),(3,3)]],indent=2))
