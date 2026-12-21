"""Target-first lookahead that back-propagates certified pieces, not bins."""
from literal_descent import *
from functools import lru_cache
from collections import Counter
from itertools import product
import sys,time

def remaining(lo,hi,proved):
 return union(((p[0],p[1]) for p in proved),lo,hi)

def load_leaves(D):
 def go(w,z,a,b,t):
  if t[0]=='leaf':yield (w,z,a,b)
  elif t[0]=='split':
   _,m,L,R=t
   yield from go(w,z,a,m,L)
   yield from go(w,z,m,b,R)
  else:
   _,p,q,C=t
   yield from go(p,q,a,b,C)
 yield from go(*D['root'],*map(lattice,D['band']),D['tree'])

def solver(depth,total,trim,lim):
 stats=Counter()
 @lru_cache(maxsize=25000)
 def search(w,z,a,b,n):
  stats['calls']+=1
  if stats['calls']>lim:raise OverflowError('bounded local search')
  got=[]
  opts=menu(w,z,total,trim,a,b,'both')
  opts=sorted(opts,key=lambda v:(min(b,v[1])-max(a,v[0]),min(a-v[0],v[1]-b)),reverse=True)
  miss=[(a,b)]
  for l,h,p,q in opts:
   for A,B in miss:
    L,H=max(l,A),min(h,B)
    if L>=H:continue
    if n==1:got.append((L,H,p,q,[]))
    else:
     for C,D,children in coalesce(search(p,q,L,H,n-1)):
      if C<D:got.append((C,D,p,q,children))
   miss=remaining(a,b,got)
   if not miss:break
  stats['cert_rows']+=len(got)
  return tuple(got)
 def coalesce(rows):
  cur=None
  for row in sorted(rows):
   a,b,*_=row
   if cur is None or a>cur[1]:
    if cur:yield cur
    cur=[a,b,[row]]
   else:
    cur[1]=max(cur[1],b);cur[2].append(row)
  if cur:yield cur
 return search,stats

def main():
 file,depth,total,trim,limit,out=sys.argv[1:]
 D=json.loads(Path(file).read_text())
 depth,total,trim,limit=map(int,(depth,total,trim,limit))
 allrows=[]; ok=0;caps=0; n=0
 t0=time.monotonic()
 for n,(w,z,a,b) in enumerate(load_leaves(D),1):
  solve,stats=solver(depth,total,trim,limit)
  try:got=solve(w,z,a,b,depth)
  except OverflowError:
   caps+=1;got=()
  miss=remaining(a,b,got)
  if not miss:ok+=1
  else:print('miss',n,len(miss),dec(miss[0][0]),dec(miss[0][1]),dict(stats),flush=True)
  allrows.append((w,z,a,b,got))
  solve.cache_clear()
  if n%25==0:print('progress',n,ok,caps,round(time.monotonic()-t0,3),flush=True)
 Path(out).write_text(json.dumps(dict(base=Path(file).name, depth=depth,total=total,trim=trim,
    complete=ok,caps=caps,leaves=allrows),separators=(',',':'))+'\n')
 print('done',n,ok,caps,round(time.monotonic()-t0,3))
if __name__=='__main__': main()
