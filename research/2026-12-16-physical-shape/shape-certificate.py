"""A counterexample to one full-shape abstract row, not a spectral gap.

Usage: python3 -B shape-certificate.py graph/ridge.dat
Regenerate that graph using the pinned #88 recipe.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from functools import cache
import hashlib,json,sys

B=set(json.loads(Path("ridge.json").read_text())["bans"])
P=sorted({b[:i] for b in B for i in range(len(b))},key=lambda p:(-len(p),p))
J=Q(1,4),Q(4,5)
assert all(J[0]<=1/(d+x)<=J[1] for d,x in product((1,2,3),J))
assert all(1/(d+J[1])>1/(d+1+J[0]) for d in (1,2))
def context(w):return next(p for p in P if w.endswith(p))
D={(s,d):context(s+d) for s,d in product(P,"123") if not any(b in s+d for b in B)}
assert all(any((s,d) in D for d in "123") for s in P)

def cf(w,l,h):
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h

@cache
def extreme(s,minimum):
 v=""
 for i in range(36):
  order="321" if (i%2==0)==minimum else "123"
  d=next(d for d in order if (s,d) in D)
  v+=d;s=D[s,d]
 return cf(v,*J)

def sets(n):
 w=[("", "111")]
 for _ in range(n): w=[(v+d,D[s,d]) for v,s in w for d in "123" if (s,d) in D]
 for v,s in w:
  a,b=cf(v,extreme(s,True)[0],extreme(s,False)[1])
  yield a,b

def graph(path):
 with path.open() as f:
  _,n,e,lo,hi,b,p,_=f.readline().split()
  assert int(n)==125 and (int(lo),int(hi))==(-155,155)
  for _ in range(int(b)+int(p)+int(hi)-int(lo)+2):next(f)
  out=[]
  for i in range(int(n)):
   next(f)
   par,l,h,_,t=map(int,next(f).split());out.append((par,Q(l,2**48),Q(h,2**48)))
   for _ in range(t+int(e)):next(f)
 return out

def tight(lo,hi,u,v):
 return lo+(hi-lo)*u,lo+(hi-lo)*v

def transform(X,Z,R,par):
 # Derivative normalized at endpoint z. For fixed endpoints the
 # function is monotone in x,z,r on J; derivative in z has
 # numerator rx-1-2rz < 0, and derivative in r is -(x-z)^2.
 V=[(-1)**par*(x-z)*(1+r*z)/(1+r*x) for x,z,r in product(X,Z,R)]
 return min(V),max(V)

def main():
 assert __debug__
 path=Path(sys.argv[1])
 sha=hashlib.sha256(path.read_bytes()).hexdigest()
 assert sha=="bed6cacbac97e5c4bba454b03af0acadfecf3c66fa9508d3e48050bd7d2a41c8"
 A=graph(path);i,j=divmod(251,125)
 assert (A[i][0],A[j][0])==(1,0)
 meta=json.loads(path.with_suffix(".json").read_text())
 assert meta["geometry"][i]==["111",1,"11"] and meta["geometry"][j]==["111",0,"11"]
 X=tight(*A[i][1:],Q(8749,10000),Q(8751,10000))
 Y=tight(*A[j][1:],Q(1249,10000),Q(1251,10000))
 R=Q(".1509999"),Q(".1510001")
 p=Q(509,500);assert p**-1696<R[0]**16<R[1]**16<p**-1695
 assert 0<X[0]<X[1]<1 and 0<Y[0]<Y[1]<1
 assert "2111" in P and "3111" in P
 assert cf("1111",Q(0),Q(1))==(Q(3,5),Q(5,8))
 assert Q(5,8)<X[0]
 Z=extreme("111",False);W=extreme("111",True)
 E=transform(W,Z,X,1);F=transform(Z,W,Y,0)
 U=E[0]+R[0]*F[0],E[1]+R[1]*F[1]
 cut=Q(".579791"),Q(".579842")
 assert 50*U[1]/64<cut[0]<cut[1]<51*U[0]/64
 a=[transform(t,Z,X,1) for t in sets(6)]
 b=[transform(t,W,Y,0) for t in sets(6)]
 b=[tuple(sorted(r*t for r,t in product(R,B))) for B in b]
 hits=sum(A[0]+B[0]<=cut[1] and A[1]+B[-1]>=cut[0] for A,B in product(a,b))
 assert hits==0
 print(json.dumps(dict(graph=sha,geometry=251,bin=-106,slice=0,atom=50,
    left=list(map(str,X)),right=list(map(str,Y)),ratio=list(map(str,R)),
    excluded=list(map(str,cut)),rectangles=len(a)*len(b),intersections=hits),indent=2))
if __name__=="__main__":main()
