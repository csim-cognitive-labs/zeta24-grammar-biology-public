import json
from itertools import product
from pathlib import Path
C=json.loads(Path('certificates27.json').read_text())
if set(map(int,C))!=set(range(512)): raise ValueError('incomplete')
for k,c in C.items():
    def bit(i,j):
        return (int(k)>>(3*i+j))&1
    if 'cross' in c:
        j,l,i,h=c['cross']
        ok=all(0<=a<3 for a in (j,l,i,h)) and (bit(i,j),bit(i,l),bit(h,j),bit(h,l))==(1,0,0,1)
    else:
        ok=all(bit(i,j)==(c['weights'][j]>=c['cuts'][i]) for i,j in product(range(3),repeat=2))
    if not ok: raise ValueError(k)
print('512 direct or crossing certificates verified')
