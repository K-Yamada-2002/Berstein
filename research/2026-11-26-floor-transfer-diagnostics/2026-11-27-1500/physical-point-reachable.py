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
  return add(mul(pt(1-t),add(A[4],mul(lim,B[4]))),mul(pt(t),add(A[5],mul(lim,B[5]))))
 cons=[]
 for i,j,f in pairs:
  A,Y_=data(I,r,i),data(J,s,j)
  if not A or not Y_ or (f and (not A[1] or not Y_[1])):continue
  V=R if A[2] and A[2]==Y_[2] else mul(R,div(Y_[3],A[3]))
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
from collections import Counter
candidates=json.loads(Path(sys.argv[6]).read_text())
baan=meta['forbidden']
P={v[:i] for v in baan for i in range(len(v))}
def ctx(w):return max((p for p in P if w.endswith(p)),key=len)
def den(i,w):
 a,b,c,d=mat(w);_,sh,an,tails,_=sides[i]
 assert [ctx(w),len(w)%2,w[-2:]]==meta['geometry'][i]
 assert not any(x in w for x in baan)
 S=F(c,d)
 assert sh[0]<=S<=sh[1]
 z=add(pt(d),mul(pt(c),tails[an]))
 return S,z
for k,(_,_,(__,__,w1),(__,__,w2)) in enumerate(candidates):
 r,p=den(I,w1);s,q=den(J,w2);rho=div(p,q);rho=mul(rho,rho)
 if not pwr[K-L][1]<=rho[0]<=rho[1]<=pwr[K-L+1][0]:continue
 pl,pr,holes,n=intervals(r,s,rho)
 g=max(holes,key=lambda t:t[1]-t[0],default=None)
 print(k,w1,w2,'holes',len(holes),'width',float(g[1]-g[0]) if g else None,'largest',list(map(float,g)) if g else None,
       'exact width',str(g[1]-g[0]) if g else None,'rho',list(map(float,rho)),'donors',n,flush=True)
 if g:break

