"""Check one exact optimistic chart hole, not exclusion from a physical sumset."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from bisect import bisect_left,bisect_right
from functools import cache
import sys,json,os
positive=os.environ.get("CHECK_SUPPORT")=="1"
g,k,a,ls,rs,r,tl,th=map(int,sys.argv[4:]); D=1<<48
T=F(tl+th,2*D);R=F(r,D)
W=json.loads(Path(sys.argv[2]).read_text())['ext'];M=Path(sys.argv[3]).read_bytes()
seq=iter(Path(sys.argv[1]).read_text().split())
assert next(seq)=='FREIMAN_DYADIC_GRAPH_V1'
num=lambda:int(next(seq))
n,e,l,h,q,p,root=map(int,[next(seq)for _ in range(7)])
B=h-l+1
iv=lambda:(F(num(),D),F(num(),D))
band=[iv()for _ in range(q)];pairs=[(num(),num(),num()) for _ in range(p)];grid=[iv() for _ in range(B+1)]
states=[]
for s in range(n):
 w=iv();par=num();shape=iv();anchor=num();nn=num()
 vals=[iv()for _ in range(nn)];moves=[]
 for j in range(e):
  i=num()
  moves.append(None if i<0 else (i,num(),num(),iv(),iv(),iv(),num(),num()))
 states.append((par,shape,anchor,vals,moves))
assert next(seq,None) is None and n*n*B*q==len(M)
assert grid[k-l][1]<=R<=grid[k-l+1][0]
assert band[a][0]<T<band[a][1]
def box(A):A=list(A);return min(A),max(A)
def plus(A,B):return A[0]+B[0],A[1]+B[1]
def times(A,B):return box(x*y for x,y in product(A,B))
def times1(A,x):return box(y*x for y in A)
def ratio(A,B):
 assert 0<B[0]
 return box(x/y for x,y in product(A,B))
def interpol(A,B,t):return plus(times1(A,1-t),times1(B,t))
@cache
def mat(w):
 a,b,c,d=1,0,0,1
 for z in reversed(w):a,b,c,d=c,d,a+int(z)*c,b+int(z)*d
 return a,b,c,d
@cache
def data(s,side,j):
 par,sx,ix,P,moves=states[s]
 r=(sx[0],sum(sx)/2,sx[1])[side]
 v=moves[j]
 if v is None:return None
 i,flag,tag,ss,_,__,lo,hi=v
 A=P[ix]; Y=states[i][3][states[i][2]]
 a,b,c,d=mat(W[j])
 val=ratio((1+r*A[0],1+r*A[1]),(d+r*b+(c+r*a)*Y[0],d+r*b+(c+r*a)*Y[1]))
 val=val[0]**2,val[1]**2
 val=max(val[0],ss[0]),min(val[1],ss[1]);assert 0<val[0]<=val[1]
 assert 0<=r<=1 and all(0<=x<=1 for ab in P for x in ab)
 def ev(idx):
  if idx==ix:return F(0),F(0)
  return box((-1 if par else 1)*(x-y)*(1+r*y)/(1+r*x) for x,y in product(P[idx],A))
 return i,flag,tag,val,ev(lo),ev(hi)
def target(s,side):
 return interpol(*data(s,side,0)[-2:],T)
a0,b0=g//n,g%n
J1=target(a0,ls);J2=target(b0,rs);J=plus(J1,times1(J2,R))
count=0;closest=None;closes=[]
upper=[x[1] for x in grid[1:]];lower=[x[0]for x in grid[:-1]]
@cache
def atoms(i,x,y):
 b=(1<<q)-1 if positive and 0<=x<=y<B else 0
 if positive and not 0<=x<=y<B:return 0
 for z in range(x,y+1):
  start=(i*B+z)*q
  row=sum(v<<m for m,v in enumerate(M[start:start+q]))
  b=b&row if positive else b|row
 return b
for u,v,flag in pairs:
 lft=data(a0,ls,u);rgt=data(b0,rs,v)
 if not lft or not rgt or flag and (not lft[1] or not rgt[1]):continue
 d1,_,tag1,scale1,*L=lft;d2,_,tag2,scale2,*H=rgt
 if tag1 and tag1==tag2:i=j=k-l
 else:
  f=times1(ratio(scale2,scale1),R)
  i=bisect_left(upper,f[0]);j=bisect_right(lower,f[1])-1
 z=atoms(d1*n+d2,i,j);t=0
 while t<q:
  if not z>>t&1:t+=1;continue
  x=t
  while t+1<q and z>>(t+1)&1:t+=1
  pl=plus(interpol(*L,band[x][0]),times1(interpol(*H,band[x][0]),R))
  pr=plus(interpol(*L,band[t][1]),times1(interpol(*H,band[t][1]),R))
  d=max(J[0]-pr[1],pl[0]-J[1]); count+=1
  if positive:
   if pl[1]<J[0] and J[1]<pr[0]:closes.append((W[u],W[v],x,t,i+l,j+l,float(min(J[0]-pl[1],pr[0]-J[1]))))
  elif not d>0:closes.append((W[u],W[v],x,t,str(d)))
  if closest is None or d<closest:closest=d
  t+=1
if positive:
 assert closes
 print(json.dumps(dict(status="fixed_chart_point_has_inward_successor",exact_successors=closes,geometry=g,bin=k,left_shape=ls,right_shape=rs,ratio=str(R),normalized_target=str(T))))
 raise SystemExit
assert not closes,closes[:10]
print(json.dumps(dict(geometry=g,bin=k,left_shape=ls,right_shape=rs,ratio=str(R),normalized_target=str(T),
 checked=count,min_separation=str(closest),min_separation_show=float(closest),status='fixed_chart_point_hole_not_spectral')))
