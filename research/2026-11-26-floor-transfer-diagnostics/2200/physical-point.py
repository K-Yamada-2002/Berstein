"""Point-parameter diagnostics, using exact two-sided bounds only for claimed holes."""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from itertools import product
import bisect,json,sys
D=1<<48
prefix,mb,gg,kk,tt=sys.argv[1:6];G,K,T=map(int,(gg,kk,tt))
meta=json.loads(Path(prefix+'.json').read_text())
v=iter(Path(prefix+'.dat').read_text().split());assert next(v)=="FREIMAN_DYADIC_GRAPH_V1"
num=lambda:int(next(v))
def view():return F(num(),D),F(num(),D)
S,E,L,H,types,P,_=[num() for _ in range(7)];B=H-L+1
rows=[view() for _ in range(types)];pairs=[(num(),num(),num()) for _ in range(P)]
pwr=[view() for _ in range(B+1)]
sides=[]
for j in range(S):
 width=view();par=num();R=view();anc=num();n=num();tails=[view() for _ in range(n)];ext=[]
 for e in range(E):
  c=num()
  if c<0:ext.append(None);continue
  spine,tag=num(),num();scale=view();view();view();i,o=num(),num()
  ext.append((c,spine,tag,scale,i,o))
 sides.append((par,R,anc,tails,ext))
assert next(v,None) is None
mask=Path(mb).read_bytes();assert len(mask)==S*S*B*types
@cache
def mat(p):
 a,b,c,d=1,0,0,1
 for j in map(int,p):a,b,c,d=b,a+j*b,d,c+j*d
 return (a,b,c,d)
def mid(iv):return (iv[0]+iv[1])/2
def add(A,B):return A[0]+B[0],A[1]+B[1]
def sub(A,B):return A[0]-B[1],A[1]-B[0]
def mul(A,B):
 z=[a*b for a,b in product(A,B)];return min(z),max(z)
def pt(x):return x,x
def div(A,B):assert B[0]>0;return mul(A,(1/B[1],1/B[0]))
I,J=divmod(G,S)
@cache
def data(i,r,e):
 p,_,anc,tails,ext=sides[i];m=ext[e]
 if m is None:return None
 c,sp,tag,sc,j,k=m;A=tails[anc]
 def phi(X):
  if X==A:return pt(F(0))
  return mul(pt((-1)**p),div(mul(sub(X,A),add(pt(F(1)),mul(pt(r),A))),add(pt(F(1)),mul(pt(r),X))))
 a,b,f,d=mat(meta['ext'][e]);_,_,cc,ct,_=sides[c]
 W=add(pt(d+r*b),mul(pt(f+r*a),ct[cc]))
 ratio=div(add(pt(F(1)),mul(pt(r),A)),W)
 return (c,sp,tag,mul(ratio,ratio),phi(tails[j]),phi(tails[k]))
def intervals(r,s,R,exact=False):
 X,Y=data(I,r,0),data(J,s,0)
 def normalized(A,B,t,lim):
  return add(mul(pt(1-t),add(A[4],mul(pt(lim),B[4]))),mul(pt(t),add(A[5],mul(pt(lim),B[5]))))
 cons=[]
 for i,j,f in pairs:
  A,Y_=data(I,r,i),data(J,s,j)
  if not A or not Y_ or (f and (not A[1] or not Y_[1])):continue
  V=pt(R) if A[2] and A[2]==Y_[2] else mul(pt(R),div(Y_[3],A[3]))
  # Include all bins that could contain this actual scale, even if rounding is ambiguous.
  lo=bisect.bisect_left([b for a,b in pwr],V[0])-1
  hi=bisect.bisect_right([a for a,b in pwr],V[1])-1
  lo=max(lo,0);hi=min(hi,B-1)
  if lo>hi:continue
  k=A[0]*S+Y_[0]
  for z,(t,u) in enumerate(rows):
   if any(mask[(k*B+kk)*types+z] for kk in range(lo,hi+1)):
    cons.append((normalized(A,Y_,t,R)[0],normalized(A,Y_,u,R)[1]))
 pl=normalized(X,Y,rows[T][0],R)[1];pr=normalized(X,Y,rows[T][1],R)[0]
 c=pl;gaps=[]
 for a,b in sorted(cons):
  if b<=pl:continue
  if a>=pr:break
  if a>c:gaps.append((c,a))
  c=max(c,b)
  if c>=pr:break
 if c<pr:gaps.append((c,pr))
 return pl,pr,gaps,len(cons)
A=sides[I][1];C=sides[J][1];k=K-L
Q=(pwr[k][1],pwr[k+1][0])
best=None
for r,s,R in product((A[0],mid(A),A[1]),(C[0],mid(C),C[1]),(Q[0],mid(Q),Q[1])):
 l,h,holes,n=intervals(r,s,R)
 m=max(holes,key=lambda g:g[1]-g[0],default=None)
 if m and (not best or (m[1]-m[0])>best[0]):
  best=(m[1]-m[0],m,r,s,R,n)
print(G,K,T,"maximum sample hole",None if not best else [float(best[0]),[float(v) for v in best[1]],*[str(v) for v in best[2:]]],flush=True)
