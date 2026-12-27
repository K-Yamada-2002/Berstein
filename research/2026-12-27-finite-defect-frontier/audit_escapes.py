"""Independent exact check of fixed all-two exterior witnesses.
Matrix arithmetic with rational sqrt(2) enclosure, no search imports."""
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal, localcontext
import json
S=10**55;s=isqrt(2*S*S);assert s*s<2*S*S<(s+1)*(s+1)
lo,hi=F(s-S,S),F(s+1-S,S)
def bounds(w):
 A,B,C,D=1,0,0,1
 for d in w:
  t=int(d);A,B,C,D=B,A+t*B,D,C+t*D
 v=[(A*x+B)/(C*x+D)for x in (lo,hi)]
 return min(v),max(v)
def dec(x):
 with localcontext() as c:c.prec=60;return str(Decimal(x.numerator)/Decimal(x.denominator))
records=[]
for r,u,v,target,side in [
 (5,'121331211222211211221','11212121221112121221212','4.311801590503168318','below'),
 (6,'1211231121211122221112','1123121111122122221111','4.31174415261938','above'),
]:
 assert '3'not in u[r:]+v[r:] and '3'in u[:r]+v[:r]
 assert max([i+1 for i,c in enumerate(u)if c=='3']+[i+1 for i,c in enumerate(v)if c=='3'])==r
 w=u[::-1]+'3'+v; central=len(u); H={}
 for i,x in enumerate(w):
  if x!='3':continue
  a,b=bounds(w[:i][::-1]);c,d=bounds(w[i+1:]); H[i]=(3+a+c,3+b+d)
 t=F(target);l,h=H[central]
 g=max([F(4)]+[bb for i,(aa,bb) in H.items()if i!=central]);assert g<l
 delta=F(1,10**13)
 if side=='below':
  assert t-delta<l<h<t
  z=isqrt(10*S*S); B_lo=(8311159988035657-339714260*F(z+1,S))/1927537420105401; B_hi=(8311159988035657-339714260*F(z,S))/1927537420105401
  assert B_hi-delta<l<h<B_lo
 else:assert t<l<h<t+delta
 assert F('4.311564289760619')<l<h<F('4.311825628470705')
 if r==6:assert F('4.311743')<l<h<F('4.311746')
 records.append(dict(radius=r,left=u,right=v,word=w,center=central,central=[str(l),str(h)],central_decimal=[dec(l),dec(h)],noncentral_upper=str(g),noncentral_upper_decimal=dec(g),target=target,side=side,maximum_distance='1e-13',all_other_three_positions=len(H)-1))
print(json.dumps(records,indent=2))
