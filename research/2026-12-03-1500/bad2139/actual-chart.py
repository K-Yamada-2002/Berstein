"""Exact outer search over all legal residual words at a synthetic chart point.
No connection from this point to physical prefixes, and no table mask.
"""
from lookup_local import read
from itertools import product
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import sys,json,os
stem,g,k,targ,RN=sys.argv[1:];g,k,targ,RN=map(int,(g,k,targ,RN));D=1<<48
m,L,H,T,G,Q=read(stem);N=len(Q);rho=F(RN,D);t=F(targ,D)
P=m['forbidden'];E=m['additional_bans']
K=[sorted({w[:i]for w in B for i in range(len(w))}|{''},key=len,reverse=True)for B in (P,E)]
def ctx(w,M):return next(x for x in M if w.endswith(x))
@cache
def step(key,d):
 z=list(key)
 if any(b in z[0]+d for b in P) or any(b in z[1]+d for b in E):return
 return (ctx(z[0]+d,K[0]),ctx(z[1]+d,K[1]))
@cache
def extremes(k):
 if os.getenv("COARSE_HULL"):return F(1,4),F(4,5)
 Z=[]
 origin=k
 for b in [0,1]:
  k=origin
  w=''
  for i in range(62):
   for d in ('321' if (i%2)^b==0 else '123'):
    j=step(k,d)
    if j is not None:break
   else:raise AssertionError
   w+=d;k=j
  val=[F(1,4),F(4,5)]
  for d in reversed(w):val=[1/(int(d)+val[1]),1/(int(d)+val[0])]
  Z.append(val)
 return Z[0][0],Z[1][1]
@cache
def mat(w):
 if not w:return 1,0,0,1
 a,b,c,d=mat(w[:-1]);q=int(w[-1]);return b,a+q*b,d,c+q*d
def cyl(m,X):
 a,b,c,d=m
 return tuple(sorted((a*x+b)/(c*x+d)for x in X))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,z):return tuple(sorted(x*z for x in a))
def get(i):
 key,par,_=m['geometry'][i];e=m['copied_base_states'][i][1]
 r,A,B=Q[i];r=r[0]
 transform=lambda x,a: (-1 if par else 1)*(x-a)*(1+r*a)/(1+r*x)
 def fg(X):
  z=[transform(x,a)for x,a in product(X,A)]
  return min(z),max(z)
 return (key,e),fg,fg(B)
a,b=g//N,g%N
kl,fl,wl=get(a);kr,fr,wr=get(b);slab=mul(add(wl,mul(wr,rho)),t)
S=[('',kl,'',kr)];leaves=[];cnt=0;cap=100000
depth=40
while S:
 l,lc,r,rc=S.pop();cnt+=1
 if cnt>cap:break
 A=cyl(mat(l),extremes(lc));B=cyl(mat(r),extremes(rc))
 x,y=add(fl(A),mul(fr(B),rho))
 if y<slab[0] or x>slab[1]:continue
 if len(l)+len(r)>=depth:
  leaves.append([l,r,float(x),float(y)])
  if len(leaves)>=8:break
  continue
 if y-x==0:raise AssertionError()
 # Split the side with wider CURRENT physical contribution.
 X=fl(A);Y=mul(fr(B),rho)
 ix=0 if X[1]-X[0]>=Y[1]-Y[0]else 1
 for d in '123':
  q=step((lc,rc)[ix],d)
  if q is None:continue
  S.append((l+d,q,r,rc) if ix==0 else (l,lc,r+d,q))
print(json.dumps(dict(chart=[g,k],scaled_target=targ,ratio=RN,visits=cnt,results=leaves,queued=len(S),
 exhausted=not S and not leaves,no_spectral_gap_claim=True)))
