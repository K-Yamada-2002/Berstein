"""Fixed physical prefix test using exact outward intervals and every possibly hit bin.

Reported holes are exclusions for this table/mask/menu's one-step image only.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from bisect import bisect_left,bisect_right
from functools import cache
import numpy as np
import json,sys
D=2**48
I=lambda n:(F(n),F(n))
def env(z):
 z=list(z);return min(z),max(z)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def mul(x,y):return env(a*b for a,b in product(x,y))
def div(x,y):assert y[0]>0;return env(a/b for a,b in product(x,y))
def square(x):assert x[0]>=0;return x[0]**2,x[1]**2
def cfmat(w):
 a,b,c,d=1,0,0,1
 for q in map(int,w):a,b,c,d=b,a+b*q,d,c+d*q
 return a,b,c,d
def intersection(x,y):return x[0]<=y[1] and y[0]<=x[1]
bas,bits,chain=sys.argv[1:4]
rowid=int(sys.argv[4] if len(sys.argv)>4 else 0)
# Use the demand row's first atom by default, or an explicit table atom.
u=json.loads(Path(chain).read_text())['chain'][rowid]
lo,hi,p,q,g,k,t,offset,last=u
if len(sys.argv)>5:t=int(sys.argv[5])
meta=json.loads(Path(bas+'.json').read_text())
data=iter(Path(bas+'.dat').read_text().split())
def i():return int(next(data))
def iv():return F(i(),D),F(i(),D)
assert next(data)=='FREIMAN_DYADIC_GRAPH_V1'
S,E,L,H,T,P,_=[i() for _ in range(7)]; B=H-L+1
band=[iv() for _ in range(T)]
pairs=[(i(),i(),i())for _ in range(P)]
grid=[iv()for _ in range(B+1)]
tables=[]
for s in range(S):
 width=iv()
 parity=i(); shape=iv(); anchor=i(); n=i()
 tails=[iv() for _ in range(n)]; ex=[]
 for _ in range(E):
  j=i();ex.append(None if j==-1 else (j,i(),i(),iv(),iv(),iv(),i(),i()))
 tables.append((parity,shape,tails,anchor,ex))
assert next(data,None) is None
mask=np.fromfile(bits,dtype='u1').reshape(S*S,B,T)
U,V=divmod(g,S); roots=(p,q); X,Y=tables[U],tables[V]
A=[]
for ix,W in zip((U,V),roots):
 parity,shape,tails,anchor,tr=tables[ix]
 _,_,c,d=cfmat(W); r=F(c,d)
 assert shape[0]<=r<=shape[1] and parity==len(W)%2
 A.append((r,tails[anchor],square(add(mul(I(c),tails[anchor]),I(d)))))
rat=div(A[0][2],A[1][2]);assert grid[k-L][1]<=rat[0]<=rat[1]<=grid[k-L+1][0]
print(json.dumps(dict(root=roots,g=g,k=k,t=t,shape=[str(x[0])for x in A],ratio=list(map(float,rat)))))
@cache
def endpoints(side,j):
 s=U if side==0 else V
 parity,shape,tails,anchor,tr=tables[s]
 r,a,_=A[side]
 C,sp,_,_,_,_,x,y=tr[j]
 proto=meta['ext'][j]; word=proto if type(proto)==str else proto[0]
 aa,b,c,d=cfmat(word)
 _,_,Tch,ach,_=tables[C]; z=Tch[ach]
 fac=square(div(add(I(1),mul(I(r),a)),add(I(d+r*b),mul(I(c+r*aa),z))))
 def z_at(tail):
  if tail==anchor:return I(0)
  x=tails[tail]; q=mul(add(x,neg(a)),div(add(I(1),mul(I(r),a)),add(I(1),mul(I(r),x))))
  return neg(q) if parity else q
 return C,sp,fac,z_at(x),z_at(y)
def affine(x,y,z):return add(mul(I(1-z),x),mul(I(z),y))
def destband(x,y,l,h):
 _,_,_,a,b=x;_,_,_,c,d=y
 return add(affine(a,b,l),mul(rat,affine(c,d,l))),add(affine(a,b,h),mul(rat,affine(c,d,h)))
pr=destband(endpoints(0,0),endpoints(1,0),band[t][0],band[t][1])
parent=(pr[0][1],pr[1][0]);assert parent[0]<=parent[1]
lo_grid=[x[0]for x in grid]; hi_grid=[x[1]for x in grid]
def evaluate(relax=False):
 outer=[];inner=[];n=0;empty=0
 for a,b,sp in pairs:
  if X[4][a] is None or Y[4][b] is None:continue
  x,y=endpoints(0,a),endpoints(1,b)
  if sp and not(x[1] and y[1]):continue
  rho=mul(rat,div(y[2],x[2]))
  start=max(0,bisect_left(hi_grid,rho[0])-1)
  end=min(B-1,bisect_right(lo_grid,rho[1])-1)
  if start>end:empty+=1;continue
  child=mask[x[0]*S+y[0],start:end+1]
  opts=child.any(axis=0) if not relax else np.ones(T,dtype='bool')
  j=0
  while j<T:
   if not opts[j]:j+=1;continue
   e=j+1
   while e<T and opts[e]:e+=1
   a0,b0=destband(x,y,band[j][0],band[e-1][1])
   aa,bb=a0[0],b0[1]
   if aa<=parent[1] and bb>=parent[0]:outer.append((aa,bb))
   if (not relax and rho[0]>=grid[start][1] and rho[1]<=grid[end+1][0] and
            child[:,j:e].all() and a0[1]<=b0[0]):
    inner.append((a0[1],b0[0]))
   j=e
   n+=1
 def gaps(L):
  a,z=parent;holes=[]
  for x,y in sorted(L):
   if x>z:break
   if y<a:continue
   if x>a:holes.append((a,x))
   a=max(a,y)
  if a<z:holes.append((a,z))
  return sorted(holes,key=lambda x:x[1]-x[0],reverse=True)
 out=gaps(outer);inn=gaps(inner)
 return dict(relax_table=relax,outer=len(outer),inner=len(inner),relevant_segments=n,offgrid_moves=empty,
             parent=list(map(float,parent)),outer_gaps=len(out),inner_gaps=len(inn),
             max_outer_gap=None if not out else [*map(float,out[0]),str(sum(out[0])/2)],
             max_inner_gap=None if not inn else list(map(float,inn[0])))
print(json.dumps(evaluate(),sort_keys=True))
print(json.dumps(evaluate(True),sort_keys=True))
