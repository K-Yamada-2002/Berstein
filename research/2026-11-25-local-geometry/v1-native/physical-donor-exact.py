"""Outer and inner one-step coverage at a fixed physical root and provisional mask."""
from fractions import Fraction as F
from pathlib import Path
from bisect import bisect_left,bisect_right
from functools import cache
from itertools import product
import json,sys
S='123';J=(F('0.2637'),F('0.7914'))
mname,mask,idx,*targets=sys.argv[1:]
m=json.load(open(mname+'.json'));r=m['root'][int(idx)]
R=m['forbidden'];roots=[r['l'],r['r']]
raw=Path(mask).read_bytes();K=list(map(tuple,m['geometry']));keys={w:i for i,w in enumerate(K)}
B=2*m['width']+1;H=m['width'];T=m['grid'];P=F(m['pitch']);depth=m['depth'];spine=m['spine'];N=len(K);mem=len(K[0][2])
assert len(raw)==N*N*B*T and set(raw)<={0,1}
bands=[(F(0),F(1))]+[(F(i,T),F(i+2,T)) for i in range(T-1)]
grid=[P**i for i in range(-H,H+2)]
contexts={w[:i] for w in R for i in range(len(w))}
def legal(w):return all(v not in w for v in R)
@cache
def ctx(w):return max((t for t in contexts if w.endswith(t)),key=len)
@cache
def canonical(w):return ctx(w),len(w)%2,w[-mem:]
@cache
def C(w):
 p,q=0,1
 for a in w:p,q=q,p+int(a)*q
 return p,q
def app(w,x):
 for d in w[::-1]:x=1/(int(d)+x)
 return x
@cache
def g(w,lower,n):
 p=''
 for _ in range(n):
  d=(max if lower else min)(x for x in S if legal(w+x))
  p+=d;w=ctx(w+d);lower=not lower
 return p
@cache
def extents(w):
 s=ctx(w)
 a=g(s,len(w)%2==0,64);b=g(s,len(w)%2!=0,64)
 x=sorted(app(a,t) for t in J);y=sorted(app(b,t) for t in J)
 X=sorted(app(w,t) for t in x);Y=sorted(app(w,t) for t in y)
 assert X[1]<Y[0]
 c,d=C(w)
 D=(c*x[0]+d,c*x[1]+d)
 return X,Y,D
E=[[u for u in m['ext'] if legal(ctx(w)+u)] for w in roots]
Fsp=[g(ctx(w),len(w)%2==0,spine) for w in roots]
uHs=[];iHs=[];ids=[];counts=[0,0,0]
for a,b in product(*E):
 q,z=len(a),len(b)
 deep=q+z>depth
 if q+z==0:continue
 if deep and not (0<q==z<=spine and a[:-1]==Fsp[0][:q-1] and b[:-1]==Fsp[1][:z-1]):continue
 L=roots[0]+a;R0=roots[1]+b
 (x,y,H0),(u,v,H1)=extents(L),extents(R0)
 V=(H0[0]/H1[1])**2,(H0[1]/H1[0])**2
 bins=range(max(0,bisect_left(grid,V[0])-1),min(B,bisect_right(grid,V[1])))
 state=keys[canonical(L)]*N+keys[canonical(R0)]
 counts[0]+=1
 if not bins:continue
 for i,(f,t) in enumerate(bands):
  bits=[raw[(state*B+k)*T+i] for k in bins]
  if not any(bits):continue
  l0=3+(1-f)*(x[0]+u[0])+f*(y[0]+v[0])
  l1=3+(1-f)*(x[1]+u[1])+f*(y[1]+v[1])
  h0=3+(1-t)*(x[0]+u[0])+t*(y[0]+v[0])
  h1=3+(1-t)*(x[1]+u[1])+t*(y[1]+v[1])
  uHs.append((l0,h1))
  ids.append((a,b,state,[k-H for k in bins],i,l0,h1))
  if all(bits) and grid[0]<=V[0]<=V[1]<=grid[-1] and l1<h0:
   iHs.append((l1,h0))
def union(ar):
 h=[]
 for a,b in sorted(ar):
  if h and a<=h[-1][1]:h[-1]=(h[-1][0],max(b,h[-1][1]))
  else:h.append((a,b))
 return h
W,X=union(iHs),union(uHs)
def dec(a):
 if a is None:return None
 return str(float((a-F('4.1'))*10**12))+'e-12 relative to q'
for t in targets or ['4.1']:
 z=F(t)
 def describe(A):
  A=sorted(A)
  match=next((s for s in A if s[0]<=z<=s[1]),None)
  if match:return list(map(dec,match))
  a=max((b for a,b in A if b<z),default=None)
  b=min((a for a,b in A if z<a),default=None)
  return ['GAP_IN_MASK',dec(a),dec(b)]
 used=[(a,b,j,ks,k) for a,b,j,ks,k,x,y in ids if x<=z<=y]
 print('actual possible covering child arcs',len(used),'examples',used[:10])
 print(mname,mask,idx,'moves',counts[0],'merged',len(W),len(X),'target',t,'inner',describe(W),'outer',describe(X))
