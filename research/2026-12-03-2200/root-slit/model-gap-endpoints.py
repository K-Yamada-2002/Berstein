"""Exact left/right endpoints of a gap in one fixed-root height image.
No absolute exclusion in M or L is claimed.
"""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from collections import defaultdict
from math import isqrt
from decimal import Decimal,localcontext
import json,sys
from sympy import factorint
B=tuple(sys.argv[1].split(','))
L,R=sys.argv[2].split('/')
at=F(sys.argv[3]);J=(F(1,4),F(4,5))
P=sorted({w[:i] for w in B for i in range(len(w))},key=lambda w:(-len(w),w))
assert all(F(1,4)<=1/(d+F(4,5))<=1/(d+F(1,4))<=F(4,5)for d in (1,2,3))
assert 1/(3+J[0])<1/(2+J[1]) and 1/(2+J[0])<1/(1+J[1])
def good(w):return not any(t in w for t in B)
assert good(L)and good(R)
@cache
def state(w):return next(s for s in P if w.endswith(s))
def cf(w,z):
 for d in reversed(w):z=1/(int(d)+z)
 return z
@cache
def hull(w):
 x,y=(cf(w,a)for a in J)
 return min(x,y),max(x,y)
def grow(s):
 return tuple(d for d in '123' if good(s+d))
assert all(grow(s)for s in P if good(s))
def greedy(w,hi):
 s=state(w);prefix=w;step=len(w)
 if step%2:hi=not hi
 path={};seq=''
 while (s,hi) not in path:
  path[(s,hi)]=len(seq)
  opts=grow(s);d=opts[0] if hi else opts[-1]
  seq+=d;s=state(s+d);hi=not hi
 i=path[(s,hi)]
 return prefix+seq[:i],seq[i:]
def matrix(w):
 a,b,c,d=1,0,0,1
 for e in map(int,w):a,b,c,d=b,a+e*b,d,c+e*d
 return a,b,c,d
@cache
def radical_period(x):
 w,p=x;a,b,c,d=matrix(p);Q=(a-d)**2+4*b*c
 norm=1;D=1
 for s,n in factorint(Q).items():
  s=int(s);norm*=s**(n//2);D*=s**(n%2)
 u,v=F(a-d,2*c),F(norm,2*c)
 a,b,c,d=matrix(w);A,B,U,V=a*u+b,a*v,c*u+d,c*v
 denom=U*U-V*V*D
 return F((A*U-B*V*D),denom),F(B*U-A*V,denom),D
@cache
def enclosure(x):
 w,p=x;z=(w+p*100)[:100]
 return hull(z)
def extreme(p,q,hi):
 x,y=greedy(p,hi),greedy(q,hi);a,b=enclosure(x);c,d=enclosure(y)
 return [3+a+c,3+b+d,p,q,x,y]
def exact(x,y):
 a,b,p=radical_period(x);c,d,q=radical_period(y);z=defaultdict(F);z[p]+=b;z[q]+=d
 c+=a+3+z.pop(1,F(0))
 return (c,tuple(sorted((k,v)for k,v in z.items()if v)))
Q=[(L,R)];done=[[],[]];visits=0
while Q:
 p,q=Q.pop();visits+=1
 assert visits<100000 and len(p)+len(q)<=64
 a,b=hull(p);c,d=hull(q)
 if 3+b+d<at:
  done[0].append(extreme(p,q,True));continue
 if at<3+a+c:
  done[1].append(extreme(p,q,False));continue
 if b-a>=d-c:Q.extend((p+z,q)for z in grow(state(p)))
 else:Q.extend((p,q+z)for z in grow(state(q)))
def result(leaves,side):
 x=max(leaves,key=lambda s:s[0]) if side==0 else min(leaves,key=lambda s:s[1])
 a,b,p,q,l,r=x;k=exact(l,r)
 for row in leaves:
  if row is x:continue
  if (row[1]<a if side==0 else b<row[0]):continue
  assert exact(row[-2],row[-1])==k, (row,x)
 assert (b<at if side==0 else at<a)
 with localcontext()as ctx:
  ctx.prec=46
  v=(a+b)/2
  approx=str(Decimal(v.numerator)/Decimal(v.denominator))
 return dict(prefixes=[p,q],tails=[l,r],coefficients=[str(k[0]),[[i,str(z)]for i,z in k[1]]],
   strict_enclosure=[str(a),str(b)],decimal=approx),a,b
left,a,b=result(done[0],0);right,c,d=result(done[1],1)
print(json.dumps(dict(root=[L,R],bans=B,split=str(at),visits=visits,leaves=list(map(len,done)),
 scope="marked-height image, not absolute spectrum",left=left,right=right,width_bounds=[str(c-b),str(d-a)])))
