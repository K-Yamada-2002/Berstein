from fractions import Fraction as F
from itertools import product
import json
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mat(w):
 M=(1,0,0,1)
 for k in map(int,w):M=mul(M,(0,1,1,k))
 return M
def app(M,z):
 a,b,c,d=M;return (a*z+b)/(c*z+d)
A,B=mat("1112"),mat("2111")
assert A==(2,5,3,8) and B==(2,3,5,8)
checks=0;imin=F(1);imax=F(0)
for n in range(0,6):
 for w0 in product("123",repeat=n):
  w="".join(w0);a,b,c,d=mat(w);r=F(c,d);m=c+2*d
  WU,WV=mat(w+"1112"),mat(w+"2111")
  for z in (F(0),F(1,4),F(1,2),F(4,5),F(1),r):
   f=F(1,1)/(1-F(1,4)*(1/(2+z)-1/(2+r))**2)
   val=app(WU,z)-app(WV,z)
   assert val==F((-1)**len(w),m*m)*f
   assert f>=1 and (f==1)==(z==r)
   if z!=r:
    v=(f-1)/(z-r)**2
    imin=min(imin,v);imax=max(imax,v)
   checks+=1
print(json.dumps(dict(checked_identities=checks,quadratic_coefficient_bounds=[str(imin),str(imax)]),indent=2))
