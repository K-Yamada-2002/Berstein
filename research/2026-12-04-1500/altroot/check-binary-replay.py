from fractions import Fraction as F
from itertools import product
from math import gcd
from json import dumps
scale=10**14
states=('', '1','12','121','1212')
x=[100000000000000,95265211534834,86992514197576,77161345392242,38991099811703]
def mat(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+b*k,d,c+d*k
 return a,b,c,d
A=[[0]*5 for _ in range(5)]
for w in map(''.join,product('12',repeat=12)):
 _,_,c,d=mat(w);q=(5*scale)//(4*c+5*d)
 for i,p in enumerate(states):
  z=p+w
  if '12121' not in z:
   j=max(j for j,t in enumerate(states) if z.endswith(t))
   A[i][j]+=q
rat=[F(sum(a*b for a,b in zip(row,x)),scale*y)for row,y in zip(A,x)]
assert min(rat)>F(1000274,1000000)
# The minimum derivative on J for 12 symbols is at least 2^-32.
assert all(mat(w)[2]*F(4,5)+mat(w)[3]<2**16 for w in ('2'*12,)) # digitwise monotonic
# At s=1/2+1/100000 shrink each summand by at most 1-224/1000000
# since exp(-x) >= 1-x and log(2)<0.7.
assert min(rat)*(1-F(224,1000000))>1
# A finite return-block sub-IFS: find k with (A/scale)^k_{00}>1.
v=[scale,0,0,0,0]
for k in range(1,20000):
 v=[sum(a*b for a,b in zip(row,v))//scale for row in A]
 if v[0]>scale:break
else:raise AssertionError('no finite return')
print(dumps(dict(A=A,ratio_min=str(min(rat)),k=k,return_lower_bound=f'{v[0]}/{scale}',discriminants=[8,85])))
# Explicit quadratic point of alternate guarded root and input 22 pads.
B=('1313','21312','311131213','312131113','3131','12121')
P=('1113331332221','12133211213322')
assert all(not any(b in z+'222222222'for b in B)for z in P)
def real(w):
 a,b,c,d=mat(w)
 # (a(sqrt2-1)+b)/(c(sqrt2-1)+d)
 u=b-a;v=d-c
 return F(u*v-2*a*c,v*v-2*c*c),F(a*v-u*c,v*v-2*c*c)
ws=list(map(real,P)); a=3+ws[0][0]+ws[1][0];b=ws[0][1]+ws[1][1]
from math import isqrt
S=10**70; k=isqrt(2*S*S); Y=sorted((a+b*F(k,S),a+b*F(k+1,S)))
assert F('4.37324882161')<Y[0]<Y[1]<F('4.37324882207')
print(dumps(dict(rational=str(a),radical=str(b),point=[str(t.numerator*10**30//t.denominator)for t in Y],prefixes=P)))
