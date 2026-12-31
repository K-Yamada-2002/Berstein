"""Second exact implementation by reciprocal intervals (no matrix imports)."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
Q=1<<100;n=isqrt(2*Q*Q);U=F(n-Q,Q),F(n+1-Q,Q)
T=F(41,10)
def tail(w):
 l,h=U
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
def radius(q,l,h,sg,w):
 p=1/(3+l+tail(w)[0])
 den=F(q)
 for j,d in enumerate('3'+w):
  a,b=tail(('3'+w)[j+1:])
  x,y=int(d)+l+a,int(d)+h+b
  corr=-1/(den*den)if j==0 and sg==-1 else 1/(den*den)
  assert max(x*x-T*x,y*y-T*y)+corr<0,(q,l,h,w,j)
  den*=int(d)+l
  l,h=1/(int(d)+h),1/(int(d)+l)
 assert den>=3
 assert max(a*a-T*a for a in (2+U[0],3+U[1]))+F(1,9)<0
 return p
rows=json.loads(Path('barriers-4100.json').read_text())
wanted=[(1,F(0),F(0)),(2,F(1,2),F(1,2)),(3,F(1,3),F(1,3))]+[(4,F(i,1000),F(i+1,1000))for i in range(210,500)]
assert [(q,F(l),F(h))for q,l,h,a,b in rows]==wanted
B=B2=W=F(0); mins=[None]*3; C=F(774,1000)
for q,ll,hh,a,b in rows:
 l,h=F(ll),F(hh)
 p=radius(q,l,h,1,a);r=radius(q,1-h,1-l,-1 if q==1 else 1,b)
 assert (p+r)/q**2<F(1,2)
 W=max(W,p+r);B=max(B,p,r)
 if q>=2:B2=max(B2,p,r)
 for lo,w in ((l,a),(1-h,b)):
  z=tail(w)[0] # barrier exact suffix lower
  for j,(k,ds,vv) in enumerate([(2,1,[F(0)]),(1,2,[F(0),F(5,6)]),(2,2,[F(0),F(5,6)])]):
   # Use lower and upper endpoints of each nonterminal tail; exact
   # expression evaluated directly in reciprocal form.
   m=ds**2*min((k+lo+v)-(k+lo+v)**2/(3+lo+z)for v in vv)
   mins[j]=m if mins[j] is None else min(mins[j],m)
assert B<F(266,1000) and B2<F(254,1000) and W<F(508,1000) and B+W<C
assert all(m>C for m in mins)
def scaled(v,up):
 a=v*10**9;return -(-a.numerator//a.denominator)if up else a.numerator//a.denominator
print(json.dumps(dict(charts=len(rows),D_upper=scaled(B,True),W_upper=scaled(W,True),D2_upper=scaled(B2,True),k2_terminal_lower=scaled(mins[0],False),k1_nonterminal_lower=scaled(mins[1],False),k2_nonterminal_lower=scaled(mins[2],False),scale=10**9)))
