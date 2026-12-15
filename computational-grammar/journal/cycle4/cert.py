import json
from pathlib import Path
C=json.loads(Path('../../certificates27.json').read_text())
assert set(map(int,C))==set(range(512))
print('''import Std
namespace Cert
def bit (m i j : Nat) := m.testBit (3*i+j)
def valid (m : Nat) (w t : List Nat) :=
  [0,1,2].all fun i => [0,1,2].all fun j => bit m i j == decide (w[j]! ≥ t[i]!)
def cross (m j l i h : Nat) :=
  [j,l,i,h].all (· < 3) && bit m i j && !(bit m i l) && !(bit m h j) && bit m h l
theorem impossible (a b c d : Nat) (h : a ≥ c) (k : b < c)
    (l : a < d) (r : b ≥ d) : False := by omega
#print axioms impossible''')
for i in range(512):
 c=C[str(i)]
 if 'cross' in c:
    j,l,a,b=c['cross']
    x=f'cross {i} {j} {l} {a} {b}'
    y=f'cross {i} {l} {j} {a} {b}'
 else:
    w,t=c['weights'],c['cuts']
    assert len(w)==len(t)==3 and min(w+t)>=0
    x=f'valid {i} {w} {t}'
    y=f'valid {511-i} {w} {t}'
 print(f'theorem audit{i} : ({x} && !({y})) = true := by decide\n#print axioms audit{i}')
print('end Cert')
