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


def overlap_chains(arcs):
 # Each endpoint bound is affine after multiplying by 1+rho. A
 # two-corner overlap therefore holds at all ratios of the subbox.
 arcs=sorted((a,h,b,k) for a,h,b,k in arcs if a<h and b<k)
 parents=list(range(len(arcs)))
 def root(i):
  while parents[i]!=i:
   parents[i]=parents[parents[i]]
   i=parents[i]
  return i
 for i,(a,h,b,k) in enumerate(arcs):
  for j in range(i+1,len(arcs)):
   c,u,d,v=arcs[j]
   if c>h:break
   if max(b,d)<=min(k,v):parents[root(j)]=root(i)
 buckets=defaultdict(list)
 for i,(a,h,b,k) in enumerate(arcs):
  buckets[root(i)].append((max(a,b),min(h,k)))
 return E.union([(min(x for x,y in B),max(y for x,y in B)) for B in buckets.values()])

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
   got=[]; extra=[]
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
      if c.get('overlap_chains',False):
       r0,r1=interval
       a0,h0,_=E.convert(L,R,u,v,k,(r0,r0),l,h)
       a1,h1,_=E.convert(L,R,u,v,k,(r1,r1),l,h)
       extra.append((a0,h0,a1,h1))
   if extra:got.extend(overlap_chains(extra))
   if not contained(required,E.union(got)):
    fail('one-step cover not closed: '+str((r,sb)))
 # Verify a physical root or union-of-roots could be consumed separately
 # after a nonempty table passes post-fixedness.
 return len(tbl)

if __name__=='__main__':
 if sys.argv[1:]==['--self-test']:
  bridges=[(F(0),F(45,100),F(1,10),F(55,100)),(F(4,10),F(9,10),F(5,10),F(1))]
  assert overlap_chains(bridges)==[[F(1,10),F(9,10)]]
  assert not contained([[F(1,10),F(9,10)]],E.union([(max(a,b),min(h,k)) for a,h,b,k in bridges]))
  print('Shared-ratio overlap mutation control passed')
 else:
  print('Verified', verify(json.load(open(sys.argv[1]))), 'post-fixed states')
