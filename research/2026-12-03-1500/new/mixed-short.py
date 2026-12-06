"""Find exact mixed-grammar point witnesses in relative slits of BOTH
homogeneous charts. Floating point nominates targets only."""
from collections import deque
from functools import cache
from fractions import Fraction as F
from bisect import bisect_left
from itertools import product
import heapq, json, math,sys
S=('131',)
T=('1312','2131','313')
G=('1312','1313','2131','3131')
r0=('111321','121331')
def expand(w,lang):
 return tuple(w+c for c in '123' if not any((w+c).endswith(b) for b in lang))
@cache
def mat(w):
 if not w:return 1,0,0,1
 a,b,c,d=mat(w[:-1]);k=int(w[-1]);return b,a+b*k,d,c+d*k
def image(w,x):
 a,b,c,d=mat(w)
 return (a*x+b)/(c*x+d)
def X(w,prec):
 one=F(1,4) if prec else 0.25
 quo=F(4,5) if prec else 0.8
 return sorted([image(w,one),image(w,quo)])
def limbs(L,R,low,high,depth,visits_hard,prec=False):
 Q=[r0];visits=0
 while Q:
  visits+=1
  if visits>visits_hard:raise RuntimeError('visit cap')
  l,r=Q.pop()
  x,y=X(l,prec),X(r,prec);lo=3+x[0]+y[0];hi=3+x[1]+y[1]
  if hi<low or lo>high:continue
  if len(l)+len(r)>=depth:
   yield (max(lo,low),min(hi,high),l,r);continue
  if mat(l)[3]<=mat(r)[3]:Q.extend((c,r) for c in expand(l,L))
  else:Q.extend((l,c) for c in expand(r,R))
def end_union(ivs,lo,hi):
 cur=lo;out=[]
 for x,y,*_ in sorted(ivs):
  if cur<x:out.append((cur,x))
  cur=max(cur,y)
 if cur<hi:out.append((cur,hi))
 return out
def lengths(slits):return (len(slits),sum(b-a for a,b in slits),max((b-a for a,b in slits),default=0.0))
def exact_exclusion(L,R,low,high):
 assert not next(limbs(L,R,low,high,55,450_000,True),None)
def main():
 low,high,d=sys.argv[1:]
 low,high,d=float(low),float(high),int(d)
 leaves=[list(limbs(B,B,low,high,d,650_000)) for B in (S,G)]
 common=end_union([v for q in leaves for v in q],low,high)
 print(json.dumps(dict(stage='nomination',range=[low,high],depth=d,leaves=list(map(len,leaves)),slits=lengths(common))),flush=True)
 if not common:return
 keep=sorted(sorted(common,key=lambda u:-(u[1]-u[0]))[:60])
 ends=[b for a,b in keep]
 for L,R in [(S,G),(G,S),(S,T),(T,S)]:
  cand=0;results=[]
  for lo,hi in keep:
   gap=hi-lo
   # Interior interval with exact rational endpoints (leave 1/16 of the nominal slit per end).
   a,b=[F(format(v,'.16f')) for v in [lo+gap/16,hi-gap/16]]
   if a>=b:continue
   for _,_,l,r in limbs(L,R,float(a),float(b),max(d,24),150000):
    x=X(l+'2'*12,True);y=X(r+'2'*12,True)
    u,v=3+x[0]+y[0],3+x[1]+y[1]
    if not a<u<=v<b:continue
    try:
     exact_exclusion(S,S,a,b)
     exact_exclusion(G,G,a,b)
    except (AssertionError,RuntimeError):continue
    results.append(dict(arms=[L,R],words=[l,r],constant_tails=2,slit=[str(a),str(b)],height_hull=[str(u),str(v)],estimate=float((u+v)/2)))
    break
   if len(results)>=5:break
  print(json.dumps(dict(stage='verified_samples',arms=[L,R],results=results)),flush=True)
if __name__=='__main__':main()
