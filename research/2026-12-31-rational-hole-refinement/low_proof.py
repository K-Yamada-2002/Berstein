"""Exact certificate: forced initial 3 of a hypothetical rational-hole peak over [4.1,4.32]."""
from fractions import Fraction as F
from verify import side,mob
from pathlib import Path
import json
rows=json.loads(Path('barriers-4100.json').read_text())
wanted=[(1,F(0),F(0)),(2,F(1,2),F(1,2)),(3,F(1,3),F(1,3))]+[(4,F(i,1000),F(i+1,1000))for i in range(210,500)]
assert [(q,F(l),F(h))for q,l,h,a,b in rows]==wanted
boxes=[];widths=[]
for q,ll,hh,a,b in rows:
 l,h=F(ll),F(hh);p=[]
 for x,y,w,sg in [(l,h,a,1),(1-h,1-l,b,-1 if q==1 else 1)]:
  D=side(q,x,y,sg,w,F(41,10));zlo=mob(w)[0]
  assert D==1/(3+x+zlo)
  p.append(D);boxes.append((q,x,y,zlo,D))
 widths.append(sum(p))
assert all(w/q**2<F(1,2)for w,(q,*_)in zip(widths,rows))
D=max(x[-1]for x in boxes);W=max(widths);D2=max(x[-1]for x in boxes if x[0]>=2)
B=F(266,1000); B2=F(254,1000);H=F(774,1000)
assert D<B and D2<B2 and D+W<H and W<F(508,1000)
assert B+H/4<F(1,2)
for r in (F(1,2),F(1)):assert 2*r>B+H*r*r
for r in (F(1,2),F(79,100)):assert r>B2+H*r*r
# All independent base scalar checks required by the earlier hole/legendre argument.
for t,q,b in ((F(108,25),1,F(22,100)),(F(108,25),2,F(228,1000)),(F(113,25),1,F(21,100))):
 assert t*b+(b/q)**2<1
assert F(41,10)/2-F(1,4)>1
assert 25-5*F(108,25)-1>0
assert F(102,25)**2-F(108,25)*F(102,25)+1>0
assert F(25,102)+F(22,1600)>F(1,4)
assert F(219,50)**2-F(108,25)*F(219,50)-F(1,4)>0
assert F(228,1000)+F(22,100)*F(228,1000)**2>F(4,17)
def m(k,z):
 return min((k+l+z)*(3-k+w-z)/(3+l+w)for q,l,h,w,D in boxes)
a=m(2,F(0));b=min(m(2,F(0)),m(2,F(5,6)));c=min(m(1,F(0)),m(1,F(5,6)))
assert a>H and 4*b>H and 4*c>H
# All candidate CF digits <=3; first 1 and 2 now excluded.
# For k=3, the b,Q>=3 estimates can yield new exclusions.
largeB=max(D for q,l,h,w,D in boxes if q>=3);largeW=max(widths[2:]);largeH=largeB+largeW
print(json.dumps(dict(charts=len(rows),D=str(D),W=str(W),D2=str(D2),k2terminal=str(a),k1nonterminal=str(4*c),k2nonterminal=str(4*b),largeH=str(largeH)),indent=2))
