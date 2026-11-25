"""Check a proposed post-fixed table using exact fractions. Does not generate a table."""
import importlib.util
from collections import defaultdict
from bisect import bisect_left,bisect_right
import json,sys
from itertools import product
from fractions import Fraction as F
spec=importlib.util.spec_from_file_location('exact_transfer','exact-transfer.py')
E=importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)

def fail(s): raise ValueError(s)
def contained(target,cover):
 if not cover:return False
 return all(any(a<=l and h<=b for a,b in cover) for l,h in target)

def intersect(a,b):
 return E.union([(max(l,x),min(h,y)) for l,h in a for x,y in b if max(l,x)<min(h,y)])

def verify(c):
 k,T,steps=c['suffix'],c['max_move'],c.get('subbins',1)
 n=c['tiles']
 if not isinstance(k,int) or k<4 or not isinstance(T,int) or T<1 or T>6 or n<2 or not 1<=steps<=12:fail('dimensions')
 pitch=F(c['pitch']); lo,hi=c['ratio_indices']
 if not (pitch>1 and -2000<=lo<=hi<=2000):fail('ratio grid')
 grid=[pitch**i for i in range(lo,hi+2)]
 tbl={}
 def code(x,p,y,q,b):return (x,p,y,q,b)
 for x,p,y,q,b,tiles in c['rows']:
  if not len(x)==len(y)==k or set(x+y)-set('123') or not E.legal(x) or not E.legal(y) or p not in (0,1) or q not in (0,1) or not lo<=b<=hi:
    fail('invalid side state or bin')
  r=code(x,p,y,q,b)
  if r in tbl or any(not 0<=i<j<=n for i,j in tiles):
    fail('row error')
  tbl[r]=E.union([(F(i,n),F(j,n)) for i,j in tiles])
  if not tbl[r]:fail('empty row')
 if not tbl:fail('empty table')
 def bins(aux):
  a,b=aux
  if a<grid[0] or b>grid[-1]:return []
  return range(max(0,bisect_left(grid,a)-1)+lo,min(len(grid)-1,bisect_right(grid,b))+lo)
 # Prefix padding only to encode orientation parity of the state;
 # legality is tested using the actual suffix, never the padding.
 def rep(w,p):return ('2' if len(w)%2!=p else '')+w
 def dest(w,p,z): return ((w+z)[-k:],(p+len(z))%2)
 for r,required in tbl.items():
  x,p,y,q,b=r
  L,R=rep(x,p),rep(y,q)
  g=grid[b-lo];jump=(grid[b-lo+1]-g)/steps
  for sb in range(steps):
   interval=(g+sb*jump,g+(sb+1)*jump)
   got=[]
   for u,v in E.arcs(L,R,T):
    xt,pt=dest(x,p,u);yt,qt=dest(y,q,v)
    _,_,rat=E.convert(L,R,u,v,k,interval)
    sub=tuple(bins(rat))
    if not sub:continue
    allowed=[[F(0),F(1)]]
    for b1 in sub:
      allowed=intersect(allowed,tbl.get(code(xt,pt,yt,qt,b1),[]))
      if not allowed:break
    for l,h in allowed:
      a,z,_=E.convert(L,R,u,v,k,interval,l,h)
      got.append((a,z))
   if not contained(required,E.union(got)):
    fail('one-step cover not closed: '+str((r,sb)))
 # Verify a physical root or union-of-roots could be consumed separately
 # after a nonempty table passes post-fixedness.
 return len(tbl)

if __name__=='__main__':
 print('Verified', verify(json.load(open(sys.argv[1]))), 'post-fixed states')
