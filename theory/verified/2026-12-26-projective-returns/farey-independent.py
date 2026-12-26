from fractions import Fraction as Q
from math import gcd,isqrt
import json
P=10**24;s=isqrt(2*P*P)
xi=(Q(s-P,P),Q(s+1-P,P))
def iv(v):return v if isinstance(v,tuple) else (Q(v),Q(v))
def plus(a,b):
 a,b=iv(a),iv(b);return a[0]+b[0],a[1]+b[1]
def neg(a):
 a=iv(a);return -a[1],-a[0]
def sub(a,b):return plus(a,neg(b))
def mul(a,b):
 a,b=iv(a),iv(b);v=[x*y for x in a for y in b];return min(v),max(v)
def div(a,b):
 b=iv(b);assert b[0]>0;return mul(a,(1/b[1],1/b[0]))
def squ(a):return mul(a,a)
d=squ(div(plus(2,xi),plus(1,squ(xi))))
def solve(B,eps,L,H,lo,hi,N,alt=False):
 B,eps,L,H,lo,hi=map(Q,(B,eps,L,H,lo,hi));r=plus(xi,(-eps,eps));lam=(L,H)
 def X(t):
  return div(mul(mul(d,plus(1,mul(r,xi))),sub(t,xi)),plus(1,mul(r,t)))
 holes=[]
 for q in range(1,N+1):
  for p in range(q+1):
   if gcd(p,q)!=1:continue
   t=Q(p,q);a=div(mul(d,squ(plus(1,mul(r,xi)))),mul(B,squ(plus(q,mul(r,p)))))
   c=X(t); l=sub(c,a)[1];h=plus(c,a)[0]
   if l<h:holes.append((l,h))
 def clean(a,b):
  if a>b:return []
  out=[]
  for l,h in sorted(holes):
   if h<=a:continue
   if l>b:break
   if l>=a:out.append((a,min(l,b)))
   a=max(a,h)
   if a>b:break
  if a<=b:out.append((a,b))
  return out
 all_=clean(X(Q(0))[0],X(Q(1))[1])
 if alt:
  outside=clean(X(Q(0))[0],X(Q(1,3))[1])+clean(X(Q(1,2))[0],X(Q(1))[1])
  pairs=[(outside,all_),(all_,outside)]
 else:pairs=[(all_,all_)]
 count=0
 for aa,bb in pairs:
  for i in aa:
   for j in bb:
    s=plus(i,mul(lam,j));count+=1
    if s[0]<=hi and s[1]>=lo:raise AssertionError((N,float(s[0]),float(s[1])))
 return dict(cap=str(B),denominator=N,excluded_open_intervals=len(holes),surviving_intervals=len(all_),tested_pairs=count,success=True)
if __name__=='__main__':
 print(json.dumps([solve('4.11','1e-7','.999995','1.000005','.431','.4314',19),solve('4.2361','1e-9','.9999999','1.0000001','.35228','.352285',217),solve('4.108','1e-7','.961','.962','-.002','.002',18,True)],indent=2))
