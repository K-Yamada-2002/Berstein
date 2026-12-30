"""Independent integer continuant replay of the local competitor bound."""
from functools import lru_cache
from pathlib import Path
from fractions import Fraction as Q
import json
R=Path('necessary-complete.json')
if not R.exists():R=Path('../2026-11-24-near-4p1/necessary-complete.json')
ban=json.loads(R.read_text())
assert len(ban)==39 and set(ban)=={w[::-1] for w in ban}
J=((2637,10000),(7914,10000));lo=40999999998;hi=41000000002;D=10**10
def mat(w):
 a,b,c,d=1,0,0,1
 for digit in map(int,w):
  a,b,c,d=b,a+b*digit,d,c+d*digit
 return a,b,c,d
@lru_cache(None)
def box(w):
 a,b,c,d=mat(w)
 x=[(a*n+b*q,c*n+d*q) for n,q in J]
 if len(w)%2:x.reverse()
 return x
def bounds(w,i,j):
 n,p=box(w[:i][::-1])[j];m,q=box(w[i+1:])[j]
 return 3*p*q+n*q+m*p,p*q
def hi_cut(h):return h[0]*D>h[1]*hi
def lo_cut(h):return h[0]*D<h[1]*lo
for w in ban:
 assert any(hi_cut(bounds(w,i,0)) for i,d in enumerate(w) if d=='3')
p=[('','')]; C=[]
for n in range(1,19):
 states=[]
 for a,b in p:
  for x in '123':
   left=a+x; pre=left[::-1]+'3'
   for y in '123':
    right=b+y
    if left>right:continue
    w=pre+right
    if hi_cut(bounds(w,n,0)) or lo_cut(bounds(w,n,1)):continue
    if any(r in w for r in ban):continue
    if any(i!=n and d=='3' and hi_cut(bounds(w,i,0)) for i,d in enumerate(w)):continue
    states.append((left,right))
 p=states;C.append(len(p))
assert len(p)==135807
best=Q(0)
for a,b in p:
 w=a[::-1]+'3'+b
 for i in range(7,30):
  if i!=18 and w[i]=='3':
   x,y=bounds(w,i,1)
   if best.numerator*y<best.denominator*x:best=Q(x,y)
assert best==Q(186534776555757548638,45536626924685218623)<Q("4.096368")
print(json.dumps(dict(counts=C,radius=11,max=str(best),upper=float(best))))
