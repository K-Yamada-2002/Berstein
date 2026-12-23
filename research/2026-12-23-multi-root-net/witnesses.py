"""Find strict marked maxima with finite words and all-2 exteriors.
Independent witness replay uses exact Fraction arithmetic (no search pruning).
The witnesses certify proximity only, not interval inclusion."""
from heapq import heappop,heappush
from math import isqrt
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json,sys
S=10**30
J=(S//4,4*S//5)
Z=isqrt(2*S*S)-S
T=(Z,Z+1)
Q=1<<60
def advance(pair,d):
 l,h=pair
 return (S*S//(d*S+h),-(-S*S//(d*S+l)))
@lru_cache(maxsize=100000)
def hull(w,kind):
 a=J if kind==0 else T
 for d in w[::-1]:a=advance(a,int(d))
 return a
def central(a,b,kind):
 x,y=hull(a,kind),hull(b,kind)
 return 3*S+x[0]+y[0],3*S+x[1]+y[1]
def boxes(a,b,kind):
 word=a[::-1]+'3'+b
 j=J if kind==0 else T
 r=[None]*(len(word)+1);r[-1]=j
 for k in range(len(word)-1,-1,-1):r[k]=advance(r[k+1],int(word[k]))
 l=j;d=[]
 for k,c in enumerate(word):
  if c=='3' and k!=len(a):
   d.append((3*S+l[0]+r[k+1][0],3*S+l[1]+r[k+1][1]))
  l=advance(l,int(c))
 return d
def point(target,eps,maxnodes=200000,maxdepth=25):
 lo,hi=target-eps,target+eps
 todo=[];count=0
 def add(a,b):
  if len(a)>maxdepth or len(b)>maxdepth:return
  if a[:min(len(a),len(b))]>b[:min(len(a),len(b))]:return
  l,h=central(a,b,0)
  if l>hi or h<lo:return
  if any(x>min(h,hi) for x,y in boxes(a,b,0)):return
  u,v=central(a,b,1)
  dist=max(0,u-target,target-v)
  heappush(todo,(dist,len(a)+len(b),a,b))
 add('','')
 while todo and count<maxnodes:
  _,_,a,b=heappop(todo);count+=1
  l,h=central(a,b,1)
  if lo<=l<=h<=hi and all(y<l for x,y in boxes(a,b,1)):
   return a,b,count,l,h
  x,y=hull(a,0),hull(b,0)
  left=len(b)==maxdepth or (len(a)<maxdepth and x[1]-x[0]>=y[1]-y[0])
  for d in '123':
   if left:add(a+d,b)
   else:add(a,b+d)
 return None
def toF(t):return F(t,Q)
def floor(f):return f.numerator*S//f.denominator
def ceil(f):return -floor(-f)
def exact_verify(a,b):
 # A separate rational implementation, use continued fraction recurrences.
 D=10**70;z=isqrt(2*D*D)-D
 assert (z+D)**2<2*D*D<(z+D+1)**2
 x0,x1=F(z,D),F(z+1,D)
 def v(w):
  p,q=x0,x1
  for d in w[::-1]:p,q=1/(int(d)+q),1/(int(d)+p)
  return p,q
 l,h=v(a);u,w=v(b);span=(3+l+u,3+h+w)
 word=a[::-1]+'3'+b
 for k,c in enumerate(word):
  if k==len(a) or c!='3':continue
  a1,b1=v(word[:k][::-1]),v(word[k+1:])
  assert 3+a1[1]+b1[1]<span[0]
 assert span[0]>F(18,5)
 return span
def repair(path,eps):
 j=json.loads(Path(path).read_text());E=F(eps)
 result=[]
 for gi,(a,b) in enumerate(j['gaps']):
  cur=toF(a);end=toF(b)
  while cur<end:
   # Want a point whose E-neighborhood covers [cur,cur+E].
   t=min(end,cur+E/2)
   y=point(floor(t),floor(E/4))
   if y is None:
    print('FAIL',gi,float(cur),float(end),flush=True);break
   u,v,count,l,h=y
   L,H=exact_verify(u,v)
   reach=L+E
   assert H-E<=cur<reach
   result.append(dict(gap=gi,arms=[u,v],height=[str(L),str(H)],searched=count,target=str(t),cover=[str(H-E),str(L+E)]))
   cur=reach
  print('gap',gi,'complete',cur>=end,'witnesses',len(result),flush=True)
  Path('repair-'+eps+'.json').write_text(json.dumps(dict(epsilon=eps,source=str(Path(path).name),gaps=j['gaps'],witnesses=result),indent=2))
if __name__=='__main__':repair(sys.argv[1],sys.argv[2])
