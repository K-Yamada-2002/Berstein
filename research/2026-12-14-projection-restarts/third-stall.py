"""Bounded exact outer screen for the common 4.182835296088381 stall."""
import sys,json
from functools import lru_cache
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-13-shared-shapes"))
from verify import BANS, J, check_entry, matrix, ordinary
lang="one"; bans=BANS[lang]
states=tuple(ordinary(lang)["pads"])
def state(w):return max((p for p in states if w.endswith(p)),key=len)
@lru_cache(None)
def children(p):
 return tuple((k,state(p+k)) for k in "123" if not any((p+k).endswith(b) for b in bans))
def num(x): return x.numerator
def den(x): return x.denominator
def mv(A,k):
 a,b,c,d=A;k=int(k)
 return b,a+k*b,d,c+k*d
def image(A,x):
 a,b,c,d=A;u,v=num(x),den(x)
 return Q(a*u+b*v,c*u+d*v)
@lru_cache(None)
def extreme(p,hi):
 A=(1,0,0,1)
 for i in range(90):
  k,p=(min if hi^(i%2) else max)(children(p));A=mv(A,k)
 return image(A,J[hi])
def bounds(p,A,par):
 return image(A,J[par]),image(A,J[not par])
@lru_cache(None)
def tail(p,A,v):
 return bounds(p,A,v)
class Arm:
 def __init__(self,p,A,v):
  self.p,self.A,self.v=p,A,v
  self.l,self.h=tail(p,A,v)
 def next(self):
  for k,j in children(self.p):yield Arm(j,mv(self.A,k),not self.v)
def root(w):
 return Arm(state(w),matrix(w),bool(len(w)%2))

here=Path(__file__).resolve().parent.parent
data=json.loads((here/"2026-12-13-shared-shapes"/"entries.json").read_text())
pairs=sorted(set(v for r in data if r["language"]==lang for group in [r["initial"],*r["supplements"]] for v in group))
pairs.append("1111111111111111113112/1111111111111111121132")
t=Q(347925473894545,2**48)
lo,hi=t+Q(1,2**47),t+Q(1,2**40)
pending=[(root(l),root(r),0) for l,r in map(lambda x:x.split("/"),pairs)]
n=deepest=0
smallest=None
while pending:
    x,y,k=pending.pop(); n+=1
    lower,upper=x.l+y.l,x.h+y.h
    if upper<lo or lower>hi:
        d=max(lo-upper,lower-hi);smallest=d if smallest is None else min(smallest,d)
        continue
    deepest=max(deepest,k)
    assert k<65
    if x.h-x.l>=y.h-y.l: pending.extend((z,y,k+1) for z in x.next())
    else: pending.extend((x,z,k+1) for z in y.next())
l,r="1111111111311311","1111111112211212"
a,b="11111111113113111321323","11111111122112122122313"
assert check_entry(l+"/"+r,lang)
for u,v in ((l,a),(r,b)):
    assert v.startswith(u)
    for k in range(len(u),len(v)):
        assert v[k] in dict(children(state(v[:k])))
    assert not any(s in state(v)+ordinary(lang)["pads"][state(v)]+"2222" for s in bans)
x0,x1=J
A0,A1=bounds(state(a),matrix(a),bool(len(a)%2))
B0,B1=bounds(state(b),matrix(b),bool(len(b)%2))
assert lo<A0+B0<=A1+B1<hi
print(json.dumps(dict(old_roots=len(pairs),visited=n,depth=deepest,separation=str(smallest),
 strict_exclusion=[str(3+lo),str(3+hi)],added_entry=l+"/"+r,prefixes=[a,b],
 witness_enclosure=[str(3+A0+B0),str(3+A1+B1)]),indent=2))
