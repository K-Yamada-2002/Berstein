"""Independent rational necessary-cover check on a deterministic sample.

The C++ filter uses fixed-point outward arithmetic. Here exact Fraction
arithmetic evaluates the Möbius maps and bounds of normalized coordinates
at the same fixed shape and ratio samples. Monotonicity in x, m, M yields a
tighter outer hull; if the C++ removed an atom, the tight rational hull must
also exclude it in at least one of the sampled parameters.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from random import Random
import sys,json
chart,old,new,dep,samples,n,root=sys.argv[1:];dep=int(dep);ns=int(samples);n=int(n);root=int(root)
lines=Path(chart).read_text().splitlines()
N,W,D,T,Q=map(int,lines[0].split());sides=[list(map(int,l.split())) for l in lines[1:N+1]]
rest=list(map(int,' '.join(lines[N+1:]).split()));cuts=rest[:W*T+1]
assert cuts[-1]==Q
@lru_cache(None)
def paths(i,d):
 if d==0:return [((),i)]
 return [((a,)+w,t) for a,j in enumerate(sides[i][:3],1) if j>=0 for w,t in paths(j,d-1)]
def value(w,t):
 for a in reversed(w):t=1/(a+t)
 return t
def normalized(x,m,M,r):return (x-m)/(M-m)*(1+r*M)/(1+r*x)
@lru_cache(None)
def cover(i,shape):
 p=sides[i];r=F(p[3]+(p[4]-p[3])*shape//2,Q)
 intervals=[]
 for w,j in paths(i,dep):
  a,b,c,d=map(lambda x:F(x,Q),sides[j][5:9])
  low,high= (value(w,a),value(w,d)) if dep%2==0 else (value(w,d),value(w,a))
  mlo,mhi,Mlo,Mhi=map(lambda x:F(x,Q),p[5:9])
  # For a physical x in the hull, monotone in x, decreasing in m,M.
  # Clamp outside [0,1] when rounding extends beyond the exact endpoints.
  l=max(F(0),normalized(low,mhi,Mhi,r))
  h=min(F(1),normalized(high,mlo,Mlo,r))
  assert l<=h
  intervals.append((l,h))
 return intervals
def bitmap(line):
 v=list(map(int,line.split()));return set(a for l,h in zip(v[::2],v[1::2]) for a in range(l,h))
oldrows=Path(old).read_text().splitlines();newrows=Path(new).read_text().splitlines()
assert len(oldrows)==len(newrows)==2*N*N*W
rng=Random(20261224)
ids={root};eligible=[i for i,row in enumerate(oldrows) if row.strip()!=newrows[i].strip()]
ids.update(rng.sample(eligible,min(n,len(eligible))))
xy=[(1,1),(0,0),(2,2),(0,2),(2,0)]
removed_total=0;additional=0
for id in sorted(ids):
 prior=bitmap(oldrows[id]);kept=bitmap(newrows[id]);assert kept<=prior
 g,k=divmod(id,W);k-=W;i,j,sign=g//2//N,g//2%N,g%2
 eligible=prior.copy()
 for s in range(ns):
  x,y=xy[s//2];lam=F(cuts[W*T+(k+s%2)*T],Q);a=cover(i,x);b=cover(j,y)
  if sign:b=[(1-h,1-l)for l,h in b]
  sums=sorted(((p+lam*r)/(1+lam),(q+lam*t)/(1+lam))for p,q in a for r,t in b)
  merged=[]
  for l,h in sums:
   if merged and l<=merged[-1][1]:merged[-1]=(merged[-1][0],max(h,merged[-1][1]))
   else:merged.append((l,h))
  eligible={v for v in eligible if any(l<=F(v,D) and F(v+1,D)<=h for l,h in merged)}
 assert eligible<=kept,(id,sorted(eligible-kept))
 removed_total+=len(prior-kept);additional+=len(kept-eligible)
print(json.dumps({'sampled_rows':len(ids),'removed_atoms_rechecked':removed_total,'additional_fraction_rejections':additional,'root':root,'root_remaining':list(sorted(bitmap(newrows[root])))}))
