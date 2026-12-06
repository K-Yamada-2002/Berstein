import sys
from fractions import Fraction as Q
from functools import cache
from json import dumps
from math import isqrt
from itertools import islice
left,right=sys.argv[1].split('/')
lo,hi=map(Q,sys.argv[2:4])
B=tuple(sys.argv[4:]); A='123'
J=Q(1,4),Q(4,5)
assert all(J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1] for d in range(1,4))
@cache
def cf(w,j=J):
 l,h=j
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
def legal(w):return not any(b in w for b in B)
assert legal(left) and legal(right)
D=10**40;s=isqrt(2*D**2);C=Q(s-D,D),Q(s+1-D,D)
def add(x,y):return tuple(3+a+b for a,b in zip(x,y))
def transform(w):
 # Map A+B sqrt(2) through reciprocal by rationalizing the denominator.
 a,b=Q(-1),Q(1)
 for d in reversed(w):
  A=a+int(d); den=A*A-2*b*b;a,b=A/den,-b/den
 return a,b
q=[(left,right)]
n=0
while q:
 p,r=q.pop();n+=1
 X,Y=cf(p),cf(r);u,v=add(X,Y)
 if v<lo or hi<u:continue
 if legal(p+'2'*max(map(len,B))) and legal(r+'2'*max(map(len,B))):
  a,b=add(cf(p,C),cf(r,C))
  if lo<a<b<hi:
   z=transform(p);w=transform(r);U=3+z[0]+w[0];V=z[1]+w[1]
   assert lo < U+V*Q(s if V>=0 else s+1,D) <= U+V*Q(s+1 if V>=0 else s,D)<hi
   print(dumps(dict(visited=n,root=[left,right],arms=[p,r],constant_tail=2,exact=[str(U),str(V)],bracket=[str(a),str(b)]))); break
 if max(len(p),len(r))>=26 or n>2*10**5: continue
 if X[1]-X[0]>=Y[1]-Y[0]:q.extend((p+d,r)for d in A if legal(p+d))
 else:q.extend((p,r+d)for d in A if legal(r+d))
else: print(dumps(dict(found=False,visited=n)))
