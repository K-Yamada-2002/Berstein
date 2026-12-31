from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from random import Random
import json,time,sys
Q=1<<192;s=isqrt(3*Q*Q)
BL=(s-Q)//2;BH=s+1-Q
roots=[('221321121112222111211221','122132112111111121222222'),('221133111121111111111112','12221111221112111222112')]
@lru_cache(maxsize=90000)
def hull(w):
 a,b=BL,BH
 for d in reversed(w):
  x=int(d)*Q;a,b=Q*Q//(x+b),(Q*Q+x+a-1)//(x+a)
 return a,b
def direct(f):return f.numerator*Q//f.denominator,-(-f.numerator*Q//f.denominator)
def scan(q,k,N=20000,depth=65):
 lo,hi=direct(q-3);stack=[roots[k]];n=0;left=right=0;closestL=0;closestR=4*Q
 while stack:
  u,v=stack.pop();n+=1;a,b=hull(u);c,d=hull(v)
  if b+d<lo:left+=1;closestL=max(closestL,b+d);continue
  if a+c>hi:right+=1;closestR=min(closestR,a+c);continue
  if n>=N or max(len(u),len(v))>=depth:return dict(closed=False,n=n,frontier=[u,v])
  if b-a>=d-c:stack.extend((u+x,v)for x in '12')
  else:stack.extend((u,v+x)for x in '12')
 return dict(closed=True,n=n,below=left,above=right,gap=[closestL+3*Q,closestR+3*Q],scale=Q)
if __name__=='__main__':
 L=F('4.126042578828871934106');H=F('4.126042578828871934268')
 R=Random(20261231)
 for i in range(int(sys.argv[1])):
  q=L+(H-L)*F(R.randrange(1<<48),1<<48)
  a=scan(q,0);b=scan(q,1)
  print(json.dumps(dict(i=i,q=str(q),A=a,B=b)),flush=True)
  if a['closed'] and b['closed']:break
