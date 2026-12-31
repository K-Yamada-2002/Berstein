"""Search for all-2 padded finite ternary defects in a tiny chain-minimum separation."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import sys,json,time
Q=1<<160
s=isqrt(3*Q*Q);sq=isqrt(2*Q*Q)
BL=(s-Q)//2; BH=s+1-Q
@lru_cache(maxsize=150000)
def apply(w,a,b):
 for d in reversed(w):
  x=int(d)*Q;a,b=Q*Q//(x+b),(Q*Q+x+a-1)//(x+a)
 return a,b
def mix(w,r):
 return apply(w,*((Q//4,4*Q//5+1) if len(w)<r else (BL,BH)))
def pad(w):return apply(w,sq-Q,sq+1-Q)
def directed(f):return f.numerator*Q//f.denominator,-(-f.numerator*Q//f.denominator)
def scan(ta,tb,r,N=200000,depth=75):
 al,ah=directed(ta-3);bl,bh=directed(tb-3)
 stack=[('','')];cnt=guard=disjoint=0;unresolved=0
 while stack:
  u,v=stack.pop();cnt+=1
  A,B=mix(u,r);C,D=mix(v,r)
  if B+D<al or A+C>bh:disjoint+=1;continue
  if len(u)>=r and len(v)>=r:
   w=u[::-1]+'3'+v
   if any(apply(w[:i][::-1],BL,BH)[0]+apply(w[i+1:],BL,BH)[0]>bh for i,z in enumerate(w)if z=='3' and i!=len(u)):
    guard+=1;continue
   a,b=pad(u);c,d=pad(v)
   if a+c>ah and b+d<bl:
    if all(pad(w[:i][::-1])[1]+pad(w[i+1:])[1]<a+c for i,z in enumerate(w)if z=='3' and i!=len(u)):
     return dict(r=r,found=True,left=u,right=v,center=[a+c+3*Q,b+d+3*Q],scale=Q,count=cnt)
  if cnt>=N:return dict(r=r,found=False,closed=False,count=cnt,guard=guard,disjoint=disjoint,unresolved=unresolved,remaining=len(stack))
  if len(u)>=depth and len(v)>=depth:unresolved+=1;continue
  if len(v)>=depth or (len(u)<depth and B-A>=D-C):
   stack.extend((u+x,v)for x in ('123' if len(u)<r else '12'))
  else:stack.extend((u,v+x)for x in ('123' if len(v)<r else '12'))
 return dict(r=r,found=False,closed=not unresolved,count=cnt,guard=guard,disjoint=disjoint,unresolved=unresolved)
if __name__=='__main__':
 ta,tb=map(F,sys.argv[1:3])
 for r in range(int(sys.argv[3])+1):
  t=time.monotonic();res=scan(ta,tb,r);res['seconds']=round(time.monotonic()-t,4);print(json.dumps(res),flush=True)
  if res['found']:break
