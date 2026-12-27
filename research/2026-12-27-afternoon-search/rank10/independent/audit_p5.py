"""Independent pass-5 landing census from rational normalized coordinates,
literal legal incoming path enumeration and exact pass-5 residual records."""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict,Counter
from functools import lru_cache
from bisect import bisect_left
import json,sys
chart,layers,plan,flags,bres=map(Path,sys.argv[1:])
L=chart.read_text().splitlines();N,W,D,T,Q=map(int,L[0].split());scale=10**10
S=[list(map(int,l.split()))for l in L[1:N+1]]
cuts=list(map(int,L[N+1].split()[::64]));part=list(map(int,L[N+2].split()))
adj=[x[:3] for x in S];mask={int(i):v for i,v in json.loads(layers.read_text())['active'].items()}
c0=F(cuts[0],Q);words=json.loads(plan.read_text())['words']
def M(w):
 a,b,c,d=1,0,0,1
 for x in w:a,b,c,d=b,a+b*x,d,c+d*x
 return a,b,c,d
@lru_cache(None)
def paths(src,n):
 if not n:return [((),src)]
 return [((d,)+w,h)for d,j in enumerate(adj[src],1)if j>=0 for w,h in paths(j,n-1)]
def bounds(src,w,t):
 _,_,_,lo,hi,m0,m1,M0,M1=S[src];_,_,_,_,_,u0,u1,v0,v1=S[t]
 lo,hi,m0,m1,M0,M1,u0,u1,v0,v1=map(lambda x:F(x,Q),(lo,hi,m0,m1,M0,M1,u0,u1,v0,v1))
 a,b,c,d=M(w)
 def width(qn,qd,m,M,u,v):
  return (v-u)*(1+qn*m)*(1+qn*M)/((M-m)*((c+qd*a)*u+d+qd*b)*((c+qd*a)*v+d+qd*b))
 low=width(lo,hi,m0,M1,u1,v0);high=width(hi,lo,m1,M0,u0,v1)
 assert 0<low<=high;return low,high
def coordinate(i,w,t):
 _,_,_,q0,q1,m0,m1,M0,M1=S[i];_,_,_,_,_,u0,u1,v0,v1=S[t]
 q0,q1,m0,m1,M0,M1,u0,v1=map(lambda x:F(x,Q),(q0,q1,m0,m1,M0,M1,u0,v1))
 a,b,c,d=M(w);lo,hi=sorted(((a*u+b)/(c*u+d)for u in (u0,v1)))
 norm=lambda x,m,M,q:(x-m)*(1+q*M)/((M-m)*(1+q*x))
 x=norm(lo,m1,M1,q0)*scale;y=norm(hi,m0,M0,q1)*scale
 return max(0,x.numerator//x.denominator),min(scale,-(-y.numerator//y.denominator))
@lru_cache(None)
def opposite(i,flip):
 r=sorted(coordinate(i,w,t)for w,t in paths(i,4));assert all(a[1]<=b[1] for a,b in zip(r,r[1:]))
 return [(scale-b,scale-a)for a,b in reversed(r)]if flip else r
other={}
for k in (6,7,8):
 for src in range(N):
  for n in range(9-k):
   for w,j in paths(src,n):
    for t in (j,part[j]):
     if t<0:continue
     lo,_=bounds(src,w,t);other[k,t]=min(other.get((k,t),F(2)),lo)
terms=defaultdict(list);summary=[]
for origin,wtext in words:
 s=len(wtext)-5
 if not 0<s<=6:continue
 w=tuple(map(int,wtext));hist=[origin]
 for d in w:
  assert mask.get(hist[-1],0)&(1<<d);hist.append(adj[hist[-1]][d-1])
 lim={};npre=0
 for k in range(s+1,9):
  for src in range(N):
   for pref,j in paths(src,k-s):
    if j!=origin:continue
    npre+=1
    for t in (hist[s],part[hist[s]]):
     if t<0 or not mask.get(t,0)&(1<<w[s]):continue
     _,up=bounds(src,pref+w[:s],t)
     for b in range(N):
      if (k,b) not in other:continue
      h=up/(c0*other[k,b])
      if h>=c0:lim[t,b]=max(lim.get((t,b),F(0)),h)
 for (t,b),bound in lim.items():
  x,y=coordinate(t,w[s:],hist[-1])
  for side,(i,j) in enumerate(((t,b),(b,t))):
   for flip in (0,1):
    g=(i*N+j)*2+flip;terms[g].append((origin,wtext,s,b,side,flip,bound,x,y))
 summary.append([origin,wtext,s,npre,len(lim)])
print('terms',sum(map(len,terms.values())),summary,file=sys.stderr,flush=True)
found=set();nrecords=0;p5groups=set()
# Precompute integer floor/ceiling using cross-multiplication equivalent to
# rational affine formulas. Rounding is outward by at most one grid unit.
def compatible(k,z,side,flip,x,y,b):
 if side and flip:x,y=scale-y,scale-x
 ratios=[F(v,Q)for v in cuts[k:k+2]]
 h=F(z*scale,D);H=F((z+1)*scale,D)
 if side:
  a=min((1+r)*h-r*y for r in ratios);b0=max((1+r)*H-r*x for r in ratios)
 else:
  a=min(((1+r)*h-y)/r for r in ratios);b0=max(((1+r)*H-x)/r for r in ratios)
 lo=a.numerator//a.denominator;hi=b0.numerator//b0.denominator+1
 U=opposite(b,0 if side else flip)
 return any(l<=hi and h>=lo for l,h in U)
for line in bres.open():
 p,idx,*band=map(int,line.split())
 if p>5:break
 assert p==5
 g,k=divmod(idx,W)
 for origin,w,s,b,side,flip,lim,x,y in terms.get(g,()):
  if lim<(F(cuts[k],Q)if side else F(Q,cuts[k+1])):continue
  nrecords+=1;p5groups.add(g)
  for a,h in zip(band[::2],band[1::2]):
   for z in range(a,h):
    if compatible(k,z,side,flip,x,y,b):found.add((idx,z,side,s,origin,w))
expected=set()
with flags.open()as f:
 next(f)
 for line in f:
  r,z,side,s,i,w=line.split();r,z,side,s,i=map(int,(r,z,side,s,i))
  if len(w)-s==5:expected.add((r,z,side,s,i,w))
count=lambda fs:sorted([i,w,s,n]for (i,w,s),n in Counter((i,w,s)for _,_,_,s,i,w in fs).items())
out=dict(summary=summary,term_count=sum(map(len,terms.values())),residual_terms=nrecords,groups=len(p5groups),found=len(found),expected=len(expected),found_per_word=count(found),expected_per_word=count(expected),missing=len(expected-found),unexpected=len(found-expected))
assert found==expected,out
print(json.dumps(out,indent=2))
