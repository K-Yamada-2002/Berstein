"""Independent fraction replay of relative holes, plus more permissive witnesses."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import json
J=Q(5,19),Q(19,24)
@cache
def box(w):
 if not w:return J
 a,b=box(w[1:]);k=int(w[0]);return 1/(k+b),1/(k+a)
def scan(lo,hi,bans,pos):
 todo=[('11','11')];visits=0;d=0
 while todo:
  a,b=todo.pop();visits+=1;d=max(d,len(a+b))
  assert d<=64 and visits<=1000000
  x,y=box(a);z,w=box(b);l,h=3+x+z,3+y+w
  if h<lo or l>hi:continue
  if lo<l<h<hi:
   if not pos:raise AssertionError((a,b,l,h))
   return a,b,str(l),str(h),visits,d
  if y-x>=w-z:todo.extend((a+i,b)for i in '123' if not any((a+i).endswith(q)for q in bans))
  else:todo.extend((a,b+i)for i in '123' if not any((b+i).endswith(q)for q in bans))
 if pos:raise AssertionError('no matched witness')
 return visits,d
lines=Path('proof/outer-mid-131,132,231.log').read_text().splitlines()
rows=[]
for ln in lines[1:]:
 if not ln[0].isdigit():break
 L,H,S=map(int,ln.split()); a,b=3+Q(L,S),3+Q(H,S)
 lo=(9*a+b)/10;hi=(a+9*b)/10
 assert lo<hi
 exc=scan(lo,hi,['131','132','231'],False)
 hit=scan(lo,hi,['131','313'],True)
 wL,wR,*_=hit
 assert all(not q in w+'2' for w in (wL,wR)for q in ('131','313'))
 rows.append(dict(window=[str(lo),str(hi)],approx=[float(lo),float(hi)],excluded=exc,positive=hit))
print(json.dumps(rows,indent=2))
