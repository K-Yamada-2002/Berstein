"""Read finite exact proofs, independently reconstruct each rectangle and exhaustive tree."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json,sys
def check(path):
 x=json.load(open(path));case=x['case']
 if len(case)==3:d,a,T=map(F,case);b=a
 else:d,a,b,T=map(F,case)
 assert 0<d<1 and T<5 and T*d*d<4
 lines=x['certificate'];seen={r[0]:r[1:]for r in lines};assert len(seen)==len(lines)
 trie={}
 for code in seen:
  s=trie
  for c in code:
   assert 'leaf' not in s
   s=s.setdefault(c,{})
  assert not s;s['leaf']=seen[code]
 counts=[0,0];maxdepth=0;mingap=F(100)
 def recurse(t,bounds,depth=0):
  nonlocal maxdepth,mingap
  l,h,u,v=bounds
  if 'leaf' in t:
   assert len(t)==1
   c,p,q=t['leaf'];assert c in (0,1) and gcd(p,q)==1
   # Compute independently using determinants at the homogeneous basis columns.
   A,B=(p+q*a,F(q))if c==0 else(F(q)/d,d*(p+b*q))
   for x in (l,h):
    for y in (u,v):
     # Strict positivity of both bilinear polynomials, not a numerical quotient.
     r=(A-B*x)*(A+B*y);assert x+y-T*r>0 and x+y+T*r>0
     mingap=min(mingap,x+y-T*abs(r))
   counts[0]+=1;maxdepth=max(maxdepth,depth);return
  counts[1]+=1
  if set(t)=={'x','X'}:
   mid=(l+h)/2;recurse(t['x'],(l,mid,u,v),depth+1);recurse(t['X'],(mid,h,u,v),depth+1)
  elif set(t)=={'y','Y'}:
   mid=(u+v)/2;recurse(t['y'],(l,h,u,mid),depth+1);recurse(t['Y'],(l,h,mid,v),depth+1)
  else:raise AssertionError("noncovering split")
 recurse(trie,(F(1,4),F(5),F(1,4),F(5)))
 assert counts[0]==x['leaves'] if isinstance(x,dict) else True
 return dict(file=path.name,case=case,leaves=counts[0],nodes=sum(counts),maxdepth=maxdepth,strict_minimum_corner_margin=float(mingap))
if __name__=='__main__':
 paths=sorted(Path('.').glob('case-*.json'))+sorted(Path('.').glob('new-*.json'))
 print(json.dumps([check(p)for p in paths],indent=2))
