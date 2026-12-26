"""Exact rational independent recheck of normalized row-hole witnesses."""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from bisect import bisect_left
import json,sys
chart,files=sys.argv[1],sys.argv[2:]
ls=Path(chart).read_text().splitlines();N,W,D,T,Q=map(int,ls[0].split())
S=[list(map(int,l.split()))for l in ls[1:N+1]]
cuts=list(map(int,ls[N+1].split()));xy=((1,1),(0,0),(2,2),(0,2),(2,0))
def f(m,x):
 a,b,c,d=m;return (a*x+b)/(c*x+d)
def norm(x,m,M,r):return (x-m)*(1+r*M)/((M-m)*(1+r*x))
@lru_cache(None)
def axis(i,k,sample,ref=False,rvalue=None):
 row=S[i];m0,m1,M0,M1=map(lambda v:F(v,Q),row[5:9]);r=F(row[3]+(row[4]-row[3])*sample//2 if rvalue is None else rvalue,Q)
 out=[]
 def visit(j,M,n):
  if not n:
   t=S[j];l,h=sorted((f(M,F(t[5],Q)),f(M,F(t[8],Q))))
   a,b=max(F(0),norm(l,m1,M1,r)),min(F(1),norm(h,m0,M0,r));assert a<=b
   if ref:a,b=1-b,1-a
   out.append((a,b));return
  a,b,c,d=M
  for e,t in enumerate(S[j][:3],1):
   if t>=0:visit(t,(b,a+e*b,d,c+e*d),n-1)
 visit(i,(1,0,0,1),k);out.sort()
 assert all(out[i][1]<=out[i+1][1]for i in range(len(out)-1))
 return out
for path in files:
 n=0;checks=0;maxgap=F(0)
 for line in Path(path).read_text().splitlines():
  z=json.loads(line);row,a,depth,s=z['row'],z['atom'],z['depth'],z['sample'];g,k=divmod(row,W);i,j=divmod(g//2,N);sign=g%2
  p,q=xy[s//2];lam=F(cuts[(k+s%2)*T],Q)
  l,h=map(lambda x:F(x,z['scale']),z['gap']);lo,hi=(3*l+h)/4,(l+3*h)/4
  assert F(a,D)<lo<hi<F(a+1,D)
  r0,r1=z.get("shape",[None,None]);X=axis(i,depth,p,rvalue=r0);Y=axis(j,depth,q,bool(sign),rvalue=r1);E=[lam*b for a,b in Y]
  lo0,hi0=(1+lam)*lo,(1+lam)*hi
  for a,b in X:
   t=bisect_left(E,lo0-b)
   assert t==len(Y)or lam*Y[t][0]>hi0-a,(z,a,b,Y[t],lo0,hi0)
   checks+=1
  n+=1;maxgap=max(maxgap,hi-lo)
 print(json.dumps({'path':path,'verified_witnesses':n,'left_cylinder_comparisons':checks,'largest_closed_exclusion':str(maxgap)}))
