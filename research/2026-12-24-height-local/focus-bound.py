from fractions import Fraction as F
import json,sys
from pathlib import Path
cfg=json.load(open(sys.argv[1]));B=cfg['bans'];K=max(map(len,B))-1
def cf(w,a=F(0),b=F(1)):
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def extreme(prefix,lo):
 w='';ctx=prefix[-K:];par=0
 for n in range(120):
  order='321' if lo^bool(par) else '123'
  d=next(y for y in order if not any(z in ctx+y for z in B))
  ctx=(ctx+d)[-K:];w+=d;par^=1
 return cf(prefix+w)
# even-length roots with increasing maps, use exact enclosures by all-free [0,1]
x,y='111111','1231'
l=[extreme(w,True) for w in (x,y)];h=[extreme(w,False)for w in (x,y)]
m0,m1=3+sum(a for a,b in l),3+sum(b for a,b in l)
M0,M1=3+sum(a for a,b in h),3+sum(b for a,b in h)
def decimal(q,up):
 n=10**24;w=(q.numerator*n+(q.denominator-1 if up else 0))//q.denominator;return f'{w//n}.{w%n:024d}'
def bound(D,a,b):
 lo=(D-a)*m1/D+a*M1/D;hi=(D-b)*m0/D+b*M0/D
 return lo,hi
target=F('4.3118997824499431300111733')
for D in [208,416,832,1664,3328,6656]:
 F0=D//208
 for a in range(90*F0,91*F0):
  lo,hi=bound(D,a,a+1)
  if lo<=target<=hi:
   print('D',D,'root',a,a+1,'inward',decimal(lo,True),decimal(hi,False),'extension',float(target-lo))
   break
