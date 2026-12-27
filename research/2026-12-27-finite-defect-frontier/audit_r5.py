"""Independent rational-matrix all-prefix test; central maxima only.
The target window is a *necessary* exclusion in the radius-5 nonbinary
defect model. No global spectral exclusion.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from functools import lru_cache
import json,sys
N=1<<100;s=isqrt(3*N*N)
LO=F(s-N,2*N);HI=F(s+1-N,N)
@lru_cache(None)
def hull(w):
 A,B,C,D=1,0,0,1
 for z in w:
  t=int(z);A,B,C,D=B,A+t*B,D,C+t*D
 vals=[(A*x+B)/(C*x+D)for x in (LO,HI)]
 return min(vals),max(vals)
def run(a,b,dep=14):
 W=[''.join(w)for w in product('123',repeat=5)]
 stack=[];allpairs=0
 for u in W:
  l,h=hull(u)
  for v in W:
   if '3'not in u+v:continue
   allpairs+=1
   a0,b0=hull(v)
   if 3+l+a0<=b and 3+h+b0>=a:stack.append((u,v))
 roots=len(stack); count=guard=disjoint=0
 maxd=0; leaves=[]; depths={}
 while stack:
  u,v=stack.pop(); count+=1; maxd=max(maxd,len(u),len(v))
  l,h=hull(u);p,q=hull(v)
  if 3+l+p>b or 3+h+q<a:disjoint+=1;continue
  w=u[::-1]+'3'+v
  if any(3+hull(w[:i][::-1])[0]+hull(w[i+1:])[0]>b for i,z in enumerate(w)if z=='3'and i!=len(u)):
   guard+=1;continue
  if len(u)>=5+dep and len(v)>=5+dep:
   leaves.append([u,v]);break
  # alternate by length, separate from discovery choice
  if len(u)>=5+dep:choice=1
  elif len(v)>=5+dep:choice=0
  else:choice=len(u)>len(v)
  for x in '12':
   if choice==0:stack.append((u+x,v))
   else:stack.append((u,v+x))
  if count>500000:break
 return dict(target=[str(a),str(b)],eligible_pairs=allpairs,initial=roots,checked=count,disjoint=disjoint,noncentral_lower_guard=guard,max_prefix=maxd,open=len(stack),frontier=leaves,closed=not stack and not leaves)
if __name__=='__main__':
 t=F('4.31174415261938')
 for e in map(F,sys.argv[1:]):print(json.dumps(run(t-e,t+e)),flush=True)
