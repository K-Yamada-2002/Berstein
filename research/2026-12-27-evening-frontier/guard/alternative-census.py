"""Independent full landing census from rational normalized coordinates,
literal legal incoming path enumeration and exact residual records."""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict,Counter
from functools import lru_cache
from bisect import bisect_left
import json,sys
chart,layers,lowres,bres=map(Path,sys.argv[1:])
L=chart.read_text().splitlines();N,W,D,T,Q=map(int,L[0].split());scale=10**10
S=[list(map(int,l.split()))for l in L[1:N+1]]
cuts=list(map(int,L[N+1].split()[::64]));part=list(map(int,L[N+2].split()))
adj=[x[:3] for x in S];mask={int(i):v for i,v in json.loads(layers.read_text())['active'].items()}
c0=F(cuts[0],Q);words=[(17,'3132313231'),(30,'1323132313')]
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
from time import monotonic
start=monotonic()
incoming=defaultdict(list);width_min={}
# Other-arm lengths are at most six when one active symbol occurs strictly
# inside a short hand; all source-to-origin prefixes of length≤7 are needed.
for src in range(N):
 for n in range(8):
  for w,j in paths(src,n):
   if n:incoming[n,j].append((src,w))
   if n<=6:
    for t in (j,part[j]):
     if t<0:continue
     lo,_=bounds(src,w,t)
     width_min[n,t]=min(width_min.get((n,t),F(2)),lo)
other={}
for k in range(2,9):
 for b in range(N):
  lo=min(width_min.get((n,b),F(2))for n in range(9-k))
  if lo<=1:other[k,b]=lo
print('incoming paths',sum(map(len,incoming.values())), 'seconds',monotonic()-start,file=sys.stderr,flush=True)
terms=defaultdict(list);summary=[]
for origin,wtext in words:
 w=tuple(map(int,wtext));hist=[origin]
 for d in w:
  assert mask.get(hist[-1],0)&(1<<d);hist.append(adj[hist[-1]][d-1])
 for s in range(7):
  p=len(w)-s
  targets=[t for t in (hist[s],part[hist[s]])if t>=0 and mask.get(t,0)&(1<<w[s])]
  lim={}
  if s==0:
   lim={(t,b):None for t in targets for b in range(N)}
  else:
   for k in range(s+1,9):
    for t in targets:
     high=max((bounds(src,pref+w[:s],t)[1]for src,pref in incoming[k-s,origin]),default=F(0))
     for b in range(N):
      if (k,b) not in other:continue
      h=high/(c0*other[k,b])
      if h>=c0:lim[t,b]=max(lim.get((t,b),F(0)),h)
  for (t,b),bound in lim.items():
   x,y=coordinate(t,w[s:],hist[-1])
   for side,(i,j) in enumerate(((t,b),(b,t))):
    for flip in (0,1):
     g=(i*N+j)*2+flip;terms[p,g].append((origin,wtext,s,b,side,flip,bound,x,y))
  summary.append([origin,wtext,s,p,len(lim)])
print('terms',sum(map(len,terms.values())), 'groups',len(terms),'seconds',monotonic()-start,file=sys.stderr,flush=True)
def ceil(n,d):return -(-n//d)
@lru_cache(maxsize=100000)
def allowed(k,side,flip,x,y,b):
 # A coordinate interval [l,h] of the opposite axis intersects the
 # outward rounded solvable interval [floor(L), floor(H)+1] precisely
 # when H>=l-1 and L<h+1. Invert these two affine inequalities directly
 # for the integer target atom z and take both ratio-bin endpoints.
 if side and flip:x,y=scale-y,scale-x
 p0,p1=cuts[k:k+2];U=opposite(b,0 if side else flip);bits=0
 for l,h in U:
  if side:
   a=min(ceil(D*(Q*(l-1)+r*x),(Q+r)*scale)for r in (p0,p1))-1
   z=max(ceil(D*(Q*(h+1)+r*y),(Q+r)*scale)for r in (p0,p1))
  else:
   a=min(ceil(D*(Q*x+r*(l-1)),(Q+r)*scale)for r in (p0,p1))-1
   z=max(ceil(D*(Q*y+r*(h+1)),(Q+r)*scale)for r in (p0,p1))
  a=max(0,a);z=min(D,z)
  if a<z:bits|=((1<<(z-a))-1)<<a
 return bits
found=set();nrecords=0;groups=set();counts=Counter();prev=4
from itertools import chain
for line in chain((l for l in lowres.open() if l.startswith("4 ")),bres.open()):
 p,idx,*band=map(int,line.split())
 if p>12:break
 assert p>=4
 if p!=prev:
  print('pass',prev,'cumulative found',len(found),'seconds',monotonic()-start,file=sys.stderr,flush=True);prev=p
 g,k=divmod(idx,W)
 q=terms.get((p,g))
 if not q:continue
 residual=0
 for a,b in zip(band[::2],band[1::2]):residual|=((1<<(b-a))-1)<<a
 for origin,w,s,b,side,flip,lim,x,y in q:
  if lim is not None and lim<(F(cuts[k],Q)if side else F(Q,cuts[k+1])):continue
  nrecords+=1;groups.add((p,g))
  m=allowed(k,side,flip,x,y,b)&residual
  while m:
   bit=m&-m;z=bit.bit_length()-1;m^=bit
   f=(idx,z,side,s,origin,w);assert f not in found;found.add(f);counts[p]+=1

count=lambda fs:sorted([i,w,s,n]for (i,w,s),n in Counter((i,w,s)for _,_,_,s,i,w in fs).items())
from hashlib import sha256
d=' '.join(str(mask.get(i,0))for i in range(N))+'\n'+''.join(' '.join(map(str,f))+'\n'for f in sorted(found))
Path('alternative.flags.txt').write_text(d)
out=dict(summary=summary,term_count=sum(map(len,terms.values())),residual_terms=nrecords,groups=len(groups),found=len(found),counts_by_pass=dict(counts),found_per_word=count(found),word_counts=[[i,w,n]for (i,w),n in sorted(Counter((i,w)for _,_,_,s,i,w in found).items())],flags_sha=sha256(d.encode()).hexdigest(),seconds=monotonic()-start,scope='two alternative active words only; no inverse/closure proof')
print(json.dumps(out,indent=2))
