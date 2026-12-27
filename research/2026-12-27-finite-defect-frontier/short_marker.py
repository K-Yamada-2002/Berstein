"""Exact necessary search of marked ternary words with binary exteriors.
No floating search, no assumptions about noncentral upper bounds at untested words.
"""
from fractions import Fraction as F
from itertools import product
from bisect import bisect_left,bisect_right
from math import isqrt
import json,sys
N=10**40;s=isqrt(3*N*N);sqrt_lo,sqrt_hi=F(s,N),F(s+1,N)
# outward enclosing bracket of entire binary tail set.
LO=(sqrt_lo-1)/2;HI=sqrt_hi-1
def interval(word):
 a,b=LO,HI
 for x in word[::-1]:a,b=1/(int(x)+b),1/(int(x)+a)
 return a,b

def arm(r):return [(interval(''.join(x)),''.join(x))for x in product('123',repeat=r)]
def proof(r,a,b,depth):
 A=arm(r);B=sorted(arm(r)); B.sort(key=lambda x:x[0][0]); lows=[z[0][0]for z in B]; highs=[z[0][1]for z in B]
 assert highs==sorted(highs)
 queue=[];count0=0;guard=0; disjoint=0;seen=0;frontier=[];best=None
 for (lo,hi),u in A:
  for k in range(bisect_left(highs,a-3-hi),bisect_right(lows,b-3-lo)):
   queue.append((u,B[k][1],(lo,hi),B[k][0]));count0+=1
 while queue:
  u,v,L,R=queue.pop();seen+=1
  l,h=3+L[0]+R[0],3+L[1]+R[1]
  if h<a or l>b:disjoint+=1;continue
  w=u[::-1]+'3'+v
  GG=[]
  for i,c in enumerate(w):
   if c=='3'and i!=len(u):
    ll,lh=interval(w[:i][::-1]);rl,rh=interval(w[i+1:])
    GG.append((3+ll+rl,3+lh+rh))
  if any(z[0]>b for z in GG):guard+=1;continue
  if len(u)>=r+depth and len(v)>=r+depth:
   frontier.append([u,v]);continue
  if len(u)>=r+depth:choice=1
  elif len(v)>=r+depth:choice=0
  else:choice=L[1]-L[0]<R[1]-R[0]
  for x in '12':
   if choice==0:queue.append((u+x,v,interval(u+x),R))
   else:queue.append((u,v+x,L,interval(v+x)))
  if seen>200000:
   frontier.extend([[u,v]for u,v,*_ in queue]);break
 return dict(radius=r,target=[str(a),str(b)],binary_depth=depth,initial=count0,total=seen,disjoint=disjoint,guard=guard,frontier_count=len(frontier),frontier=frontier[:100],resource_limit=seen>200000)
if __name__=='__main__':
 a,b=map(F,sys.argv[1:3]);depth=int(sys.argv[3]);rmax=int(sys.argv[4])
 for r in range(rmax+1):
  z=proof(r,a,b,depth);print(json.dumps(z),flush=True)
