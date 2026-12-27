"""Bounded discovery of explicitly guarded exceptional stems, not a complete gap test."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
J=Q(5,19),Q(19,24)
@lru_cache(maxsize=200000)
def box(w):
 l,h=J
 for k in map(int,w[::-1]):l,h=1/(k+h),1/(k+l)
 return l,h
def heights(u,v,side):
 w=u[::-1]+'3'+v
 return [3+box(w[:i][::-1])[side]+box(w[i+1:])[side] for i,z in enumerate(w) if i!=len(u) and z=='3']
def starts(q,max_depth=10,limit=8000):
 cap=q-Q(1,1000)
 live=[('','')]
 for d in range(1,max_depth+1):
  new=[]
  ds='12' if d==1 else '123'
  for (u,v),i,j in product(live,ds,ds):
   a,b=u+i,v+j
   if a>b:continue
   L,H=box(a); P,R=box(b)
   if not 3+L+P<=q<=3+H+R:continue
   if any(x>cap for x in heights(a,b,0)):continue
   new.append((a,b))
  if len(new)>limit: print('limit',q,d,len(new),file=sys.stderr);break
  live=new
  good=[(a,b) for a,b in live if d>=2 and all(x<=cap for x in heights(a,b,1))]
  good.sort(key=lambda uv:(max(heights(*uv,1),default=Q(0)),uv))
  yield from good[:80]
if __name__=='__main__':
 goals={Q(int(p),int(n)) for p,n in (l.split() for l in Path(sys.argv[2] if len(sys.argv)>2 else 'goals.txt').read_text().splitlines())}
 done={Q(l.split()[0]) for l in Path(sys.argv[1]).read_text().splitlines()}
 for q in sorted(goals-done):
  for u,v in starts(q):print(q.numerator,q.denominator,u,v)
