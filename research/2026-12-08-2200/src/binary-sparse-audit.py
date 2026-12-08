"""Actual restricted tail-set exclusions, not a chart-cover failure."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import sys,json
p=json.load(open(sys.argv[1]));l,h=map(F,(p['guard_floor'],p['upper']))
assert len(p['chain'])==1;u,v=p['chain'][0][2:4]
assert all(set(w)<=set('12') for w in (u,v))
D=10**63;r=isqrt(3*D*D)
mn=F(r-D,2*D);mx=F(r+1-D,D)
@lru_cache(maxsize=40000)
def mat(w):
 if not w:return 1,0,0,1
 a,b,c,d=mat(w[:-1]);x=int(w[-1]);return b,a+x*b,d,c+x*d
@lru_cache(maxsize=40000)
def box(w):
 a,b,c,d=mat(w)
 return sorted(((a*x+b)/(c*x+d)for x in (mn,mx)))
def run(t,budget,maxdepth):
 q=[(u,v)];left=None;right=None;n=0;remaining=0
 while q and n<budget:
  x,y=q.pop();n+=1
  a,b=box(x);c,d=box(y);low,high=3+a+c,3+b+d
  if high<t:left=high if left is None else max(left,high);continue
  if low>t:right=low if right is None else min(right,low);continue
  if len(x)==len(y)==maxdepth:remaining+=1;continue
  if len(y)==maxdepth or len(x)<maxdepth and b-a>=d-c:q.extend((x+z,y)for z in '12')
  else:q.extend((x,y+z)for z in '12')
 return dict(target=str(t),nodes=n,unresolved=len(q)+remaining,
   gap=[str(left),str(right)] if not q and not remaining and left is not None and right is not None else None)
for item in map(json.loads,open(sys.argv[2])):
 if 'rank' not in item:continue
 x=run(F(item['point']),120000,56)
 print(json.dumps(dict(rank=item['rank'],coarse_multiplicity=item['outer_depth'],**x)),flush=True)
