"""Seek exactly two 3s; a finite failure only means the probe did not find one."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
import json,sys
D=10**43
r=isqrt(3*D*D)
binrange=((r-D)//2,r+1-D)
ternrange=(D//4,D*4//5)
root2=isqrt(2*D*D);pad=(root2-D,root2+1-D)
x=json.load(open(sys.argv[1])); ll,hh=map(F,[x['lower'],x['upper']])
lo=-(-ll.numerator*D//ll.denominator);hi=hh.numerator*D//hh.denominator
@lru_cache(maxsize=45000)
def cf(w,L,H):
 if not w:return L,H
 l,h=cf(w[1:],L,H)
 d=int(w[0])*D
 return D*D//(d+h),-(-D*D//(d+l))
def check(u,v):
 a,b=cf(u,*pad);c,d=cf(v,*pad)
 if not(lo<3*D+a+c<=3*D+b+d<hi):return
 p=u[::-1]+'3'+v;q=[j for j,w in enumerate(p)if w=='3' and j!=len(u)]
 if len(q)!=1:return
 j=q[0];other=3*D+cf(p[:j][::-1],*pad)[1]+cf(p[j+1:],*pad)[1]
 if other<lo:
  return dict(arms=[u,v],entry=p,height=[str(F(3*D+a+c,D)),str(F(3*D+b+d,D))],
   other_bound=str(F(other,D)),remaining='permanent 2s')
def trial(extra):
 Q=[('1','2')];n=0;cut=0
 while Q and n<500000:
  w=list(Q.pop()); n+=1
  done='3'in w[extra]; A=[cf(t,*(binrange if done or i!=extra else ternrange))for i,t in enumerate(w)]
  if 3*D+sum(z[0]for z in A)>hi or 3*D+sum(z[1]for z in A)<lo:continue
  if done:
   proof=check(*w)
   if proof:return dict(extra_side=extra,steps=n,**proof)
  if min(map(len,w))>36:cut+=1;continue
  j=0 if (len(w[1])>36 or len(w[0])<=36 and A[0][1]-A[0][0]>=A[1][1]-A[1][0]) else 1
  E=[]
  for d in ('123' if not done and j==extra else '12'):
   v=w[:];v[j]+=d
   k=cf(v[j],*pad)[0]+cf(v[1-j],*pad)[0]+3*D
   E.append((abs(2*k-lo-hi),tuple(v)))
  Q.extend(v for _,v in sorted(E,reverse=True))
 return dict(extra_side=extra,steps=n,cut=cut,queue=len(Q),found=False)
for e in int(sys.argv[2]),int(sys.argv[3]):
 p=trial(e);print(json.dumps(p),flush=True)
 if 'arms'in p:break
