"""Exact quadratic complementary pairs for a rational centered height."""
from itertools import product
from fractions import Fraction as F
from functools import cache
import argparse,json
p=argparse.ArgumentParser()
p.add_argument('value',type=F);p.add_argument('bans')
p.add_argument('--prefix',default='11/11')
p.add_argument('--depth',type=int,default=8)
p.add_argument('--period',type=int,default=6)
o=p.parse_args()
B=o.bans.split(','); A='123'; T=o.value-3
def legal(w):return all(b not in w for b in B)
@cache
def mat(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w):a,b,c,d=b,a+z*b,d,c+z*d
 return a,b,c,d
@cache
def sqf(n):
 k=1;q=2
 while q*q<=n:
  while n%(q*q)==0:n//=q*q;k*=q
  q+=1
 return k,n
def canonical(w,p):
 while w and w[-1]==p[-1]:
  w=w[:-1];p=p[-1]+p[:-1]
 return w,p
def gen(n):
 return map(''.join,product(A,repeat=n))
C=[]
for i in range(1,o.period+1):
 for w in gen(i):
  if any(i%k==0 and w[:k]*(i//k)==w for k in range(1,i)) or not legal(w*(max(map(len,B))+1)):continue
  a,b,c,d=mat(w);j,D=sqf((a-d)**2+4*b*c)
  C.append((w,F(a-d,2*c),F(j,2*c),D))
def make(prefix):
 X={}
 for i in range(o.depth+1-len(prefix)):
  for u in gen(i):
   w=prefix+u
   if not legal(w):continue
   a,b,c,d=mat(w)
   for v,r,s,D in C:
    if not legal(w+v*(max(map(len,B))+1)):continue
    u,v0=a*r+b,a*s;w0,x=c*r+d,c*s
    N=w0*w0-D*x*x
    h,k=(u*w0-D*v0*x)/N,(v0*w0-u*x)/N
    z=(h,k,D)
    wv=canonical(w,v)
    if z not in X:X[z]=wv
    else:assert X[z]==wv
 return X
a,b=o.prefix.split('/')
X,Y=make(a),make(b)
Q=[]
for (h,k,D),p in X.items():
 q=Y.get((T-h,-k,D))
 if q:Q.append((p,q,(str(h),str(k),D)))
Q.sort(key=lambda z:(sum(len(x)+len(y)for x,y in z[:2]),z))
print(json.dumps(dict(center=str(o.value),bans=B,prefix=o.prefix,period_limit=o.period,depth=o.depth,distinct_ray_values=len(X),count=len(Q),pairs=Q[:1000]),indent=2))
