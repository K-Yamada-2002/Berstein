"""Independent interval-rational verification of owner boxes. No owner's arithmetic routines."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
import json,time
t=time.monotonic()
D=10**40;q=isqrt(2*D**2)
sqrt=(F(q,D),F(q+1,D));m=tuple((x-1)/2 for x in sqrt);M=tuple(4*x for x in m)
def inv(d,ab): return F(1)/(d+ab[1]),F(1)/(d+ab[0])
def image(word,ab):
 for a in reversed(word):ab=inv(a,ab)
 return ab
def split(i):return m,inv(i+1,m),inv(i,M),inv(i,m)
def lower(ab):return ab[0]
def upper(ab):return ab[1]
def dif(b,a):return (b[0]-a[1],b[1]-a[0])
def reciprocal(ab):return (-1/ab[0],-1/ab[1])
splits=[]
for coord in [lambda ab:ab,reciprocal]:
 prev=None
 for i in (1,2,3):
  a,b,c,d=map(coord,split(i))
  L,G,R=dif(b,a),dif(c,b),dif(d,c)
  assert 0<G[0]<G[1]<min(L[0],R[0])
  assert R[1]<4*G[0]
  if i==3: assert L[1]<4*G[0]
  if i==1: assert L[0]>F(5,2)*G[1] and R[0]>F(3,2)*G[1]
  if prev is not None and coord.__name__!='reciprocal':assert G[1]<prev[0]
  prev=G
  splits.append([i,coord.__name__,float(L[0]/G[1]),float(R[0]/G[1])])
# reciprocal-coordinate gaps are exactly equal: 1-L for each split, symbolically.
# Because reciprocal of F_i(x) = i+x, no rounding comparison required.
def val(w,x):
 for d in reversed(w):x=1/(d+x)
 return x
def endpoint_w(w):
 if not w:return 0
 return min(val(w,F(0)),val(w[:-1],F(0)))
from functools import lru_cache
@lru_cache(None)
def arm(n,i,code):
 j,*w,k=map(int,code);integer=j-1;half=2*i>=n
 assert 0<=integer+half<=2 and 1<=k<=3
 assert all(1<=d<=4 for d in w)
 if integer+half==0:assert w and w[0]<=(1 if half else 3)
 l=F(i,n)+integer;r=l+F(1,n);assert endpoint_w(w)+l>=0
 ordered=[image(w,x) for x in split(k)]
 if len(w)%2:ordered.reverse()
 a,b,c,d=ordered
 assert a[1]<b[0] and b[1]<c[0] and c[1]<d[0] and a[0]+l>0
 return a[1]+r,d[0]+l,(c[1]+l)/(b[0]+l),(d[0]+r)/(a[1]+r)
covered=set();rows=moves=0;maxpieces=0;minmargin=F(1);mindelta=F(1)
for line in Path('source/boxes.txt').read_text().splitlines():
 n,i,j,*pieces=line.split();n,i,j=map(int,(n,i,j));assert n in (2,4,8,16,32,64);assert 0<=j<=i<n
 for k,l in product(range(i*64//n,(i+1)*64//n),range(j*64//n,(j+1)*64//n)):
  covered.update(((k,l),(l,k)))
 frontier=F(3,4)
 for p in pieces:
  a,b=p.split('/');L,U,G,H=arm(n,i,a);l,u,g,h=arm(n,j,b)
  assert G<h and g<H
  assert L*l<frontier<U*u
  minmargin=min(minmargin,h-G,H-g)
  mindelta=min(mindelta,frontier-L*l,U*u-frontier)
  frontier=U*u;moves+=1
 assert frontier>4
 maxpieces=max(maxpieces,len(pieces));rows+=1
assert covered==set(product(range(64),repeat=2))
print(json.dumps(dict(rows=rows,moves=moves,boxes=len(covered),maximum_pieces=maxpieces,min_log_comparison_ratio_margin=float(minmargin),min_overlap_margin=float(mindelta),split_comparisons=splits,seconds=time.monotonic()-t),indent=2))
