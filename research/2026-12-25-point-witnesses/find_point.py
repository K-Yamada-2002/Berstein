"""Find actual ultimately-2 tail witnesses in a guarded physical root band.
Float ranking only; chosen words checked with exact Q(sqrt(2)) arithmetic."""
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_left
from math import sqrt
from functools import lru_cache
import json,sys
p=Path(sys.argv[1]);root=json.loads((p/'root-binding.json').read_text());L,R=root['pair'];lo,hi=map(F,root['band'])
bans=[tuple((p/'bans').read_text().split())]*2
if p.name=='AB':
 assert root['pair']==['12111','1132']
 bans=[tuple((Path(k)/'bans').read_text().split())for k in ('A','B')]
def legal(w,B):return not any(t in w for t in B)
def mat(w):
 a,b,c,d=1,0,0,1
 for t in w:
  a,b,c,d=b,a+int(t)*b,d,c+int(t)*d
 return a,b,c,d
def approx(w):
 x=sqrt(2)-1
 for a in w[::-1]:x=1/(int(a)+x)
 return x
def exact(w):
 a,b,c,d=mat(w)
 # Mobius (a x+b)/(c x+d) at x=sqrt(2)-1.
 A,B,C,D=b-a,a,d-c,c
 den=C*C-2*D*D;assert den
 return F(A*C-2*B*D,den),F(B*C-A*D,den)
def words(root,B,n):
 todo=[root]
 for i in range(n):
  todo=[u+a for u in todo for a in '123'if legal(u+a,B)]
 return sorted((approx(w),w)for w in todo if legal(w+'2'*(max(map(len,B))+1),B))
mid=float((lo+hi)/2)
for n in range(2,10):
 A=words(L,bans[0],n);B=words(R,bans[1],n);vals=[v for v,w in B]
 best=(10,None,None)
 for x,w in A:
  i=bisect_left(vals,mid-3-x)
  for j in (i-1,i):
   if 0<=j<len(vals):
    y,v=B[j];z=3+x+y
    best=min(best,(abs(z-mid),w,v))
 e,w,v=best
 if e>=float((hi-lo)/2):continue
 A=exact(w);B=exact(v);r=3+A[0]+B[0];s=A[1]+B[1]
 # sqrt2 exact rational outward enclosure
 from math import isqrt
 Q=10**50;a=isqrt(2*Q*Q);l,h=F(a,Q),F(a+1,Q)
 y,z=sorted([r+s*l,r+s*h]);assert lo<y<z<hi
 print(json.dumps(dict(language=p.name,pair=[L,R],root_band=root['band'],tails=[w+'(2)',v+'(2)'],extension=n,radical=[str(r),str(s)],enclosure=[str(y),str(z)],approx=float((y+z)/2)),indent=2))
 break
else: raise RuntimeError('no witness')
