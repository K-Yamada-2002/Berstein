"""Independent all-pairs exact integer audit of radius-four marked-height gap.
No import from discovery. Each arm is a length-seven word with first four
digits ternary and last three binary, followed by an arbitrary binary tail.
Extrema are evaluated by reciprocal Möbius matrices.
"""
from itertools import product
from math import isqrt
from fractions import Fraction as F
import json

# Q3 represented by integer coefficients (a + b*sqrt(3))/d, d>0.
L=(8076578,-2746,1872133)
R=(10455,43,2442)
# binary endpoints (sqrt3-1)/2, sqrt3-1.
XL=(-1,1,2); XH=(-1,1,1)
def plus(a,b):
 x,y,d=a;u,v,e=b
 return (x*e+u*d,y*e+v*d,d*e)
def sign(a,b):
 if a>=0 and b>=0:return int(a>0 or b>0)
 if a<=0 and b<=0:return -int(a<0 or b<0)
 norm=a*a-3*b*b; assert norm!=0
 return (1 if norm>0 else -1)*(1 if a>0 else -1)
def cmp(x,y):
 a,b,d=x;e,f,g=y
 return sign(a*g-e*d,b*g-f*d)
def matrix(w):
 A,B,C,D=1,0,0,1
 for z in w:
  t=int(z);A,B,C,D=B,A+t*B,D,C+t*D
 return A,B,C,D
def evaluate(mat,x):
 A,B,C,D=mat;p,q,r=x
 u=A*p+B*r;v=A*q
 a=C*p+D*r;b=C*q
 n=u*a-3*v*b;m=v*a-u*b;d=a*a-3*b*b
 assert d
 if d<0:n,m,d=-n,-m,-d
 return n,m,d

# Odd length 7 reverses the extremal order. Verify each endpoint and
# calculate all marked-height rectangle hulls.
arms=[]
S=1<<100;s=isqrt(3*S*S)
def scaled(q,upper):
 a,b,d=q
 n=a*S+b*(s+(int(upper) if b>=0 else int(not upper)))
 return -(-n//d) if upper else n//d
for p in product('123',repeat=4):
 for q in product('12',repeat=3):
  w=''.join(p+q)
  mat=matrix(w);a,b=evaluate(mat,XH),evaluate(mat,XL)
  assert cmp(a,b)<0
  arms.append((w,'3' in p,a,b,scaled(a,False),scaled(b,True)))
assert len(arms)==648 and sum(x[1] for x in arms)==520
n=nbelow=nabove=exact_fallback=0; equalL=[];equalR=[]
l0,r1=scaled(L,False),scaled(R,True)
for u,lu,a,b,al,bh in arms:
 for v,lv,c,d,cl,dh in arms:
  if not(lu or lv):continue
  n+=1
  if 3*S+bh+dh<=l0:nbelow+=1;continue
  if 3*S+al+cl>=r1:nabove+=1;continue
  exact_fallback+=1
  lo,hi=plus((3,0,1),plus(a,c)),plus((3,0,1),plus(b,d))
  x,y=cmp(hi,L),cmp(lo,R)
  if x<=0:
   nbelow+=1
   if x==0:equalL.append([u,v])
  elif y>=0:
   nabove+=1
   if y==0:equalR.append([u,v])
  else:raise AssertionError((u,v,'uncovered classification'))
assert n==648**2-128**2==nbelow+nabove
assert equalL==[['1111112','1231221'],['1231221','1111112']]
assert equalR==[['1111112','1231112'],['1231112','1111112']]

# Endpoints really belong to the model and both classical spectra.
# For every tail pair in the short marker the noncentral maximum is
# strictly below the central minimum. Arbitrary binary exterior digits
# have height < 4 since each reciprocal is < 1.
w='1111'+'3'+'1231'
# Rational bracket for all binary tail values, broader than actual set.
def rational_hull(p):
 a,b=F(1,3),F(3,4)
 for z in p[::-1]:a,b=1/(int(z)+b),1/(int(z)+a)
 return a,b
hulls={}
for i,z in enumerate(w):
 if z!='3':continue
 a,b=rational_hull(w[:i][::-1]);c,d=rational_hull(w[i+1:])
 hulls[i]=(3+a+c,3+b+d)
assert hulls[4][0]>F('4.30')
assert hulls[7][1]<F('4.20')<hulls[4][0]
assert cmp((431174415261938,0,10**14),L)>0
assert cmp((4311801590503168318,0,10**18),R)<0
print(json.dumps(dict(arms=len(arms),eligible_pairs=n,below=nbelow,above=nabove,exact_fallback=exact_fallback,equal_left=equalL,equal_right=equalR,marker=w,central_hull=[str(x)for x in hulls[4]],other_three_hull=[str(x)for x in hulls[7]],left=L,right=R),indent=2))
