"""Independent exact Fraction exclusion of a rational height at fixed
chart shapes/ratio, using complete legal depth-a and depth-b cylinder hulls.
No search-graph or primary rounded traversal is imported.
"""
import sys,json
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
chart,row,atom,X,Y,rho,witness,na,nb=sys.argv[1:];row,atom,X,Y,rho,na,nb=map(int,(row,atom,X,Y,rho,na,nb))
v=list(map(int,Path(chart).read_text().split()));N,W,D,T,Q=v[:5];s=[v[5+9*i:5+9*(i+1)]for i in range(N)]
g,k=divmod(row,W);i,j,sign=g//2//N,g//2%N,g%2;x=F(witness);lam=F(rho,Q)
cuts=v[5+9*N:5+9*N+W*T+1]
assert F(atom,D)<=x<=F(atom+1,D)
assert cuts[k*T]<=rho<=cuts[(k+1)*T]
assert s[i][3]<=X<=s[i][4] and s[j][3]<=Y<=s[j][4]
def transform(w,t):
 for d in reversed(w):t=1/(d+t)
 return t
@lru_cache(None)
def paths(i,n):
 if n==0:return [((),i)]
 return [((a,)+w,t)for a,q in enumerate(s[i][:3],1)if q>=0 for w,t in paths(q,n-1)]
def hulls(i,n,R):
 r=F(R,Q);m0,m1,M0,M1=map(lambda a:F(a,Q),s[i][5:9])
 def norm(z,m,M):return max(F(0),min(F(1),(z-m)*(1+r*M)/((M-m)*(1+r*z))))
 out=[]
 for w,j in paths(i,n):
  l,h=F(s[j][5],Q),F(s[j][8],Q)
  a,b=sorted((transform(w,l),transform(w,h)))
  out.append((norm(a,m1,M1),norm(b,m0,M0)))
 return out
A=hulls(i,na,X);B=hulls(j,nb,Y)
if sign:B=[(1-h,1-l)for l,h in B]
count=0;lo=F(0);hi=F(1)
for a,b in A:
 for c,d in B:
  l,h=(a+lam*c)/(1+lam),(b+lam*d)/(1+lam)
  if l<=x<=h:count+=1
  elif h<x:lo=max(lo,h)
  elif x<l:hi=min(hi,l)
print(json.dumps(dict(row=row,atom=atom,shape=[X,Y],ratio=rho,point=str(x),depths=[na,nb],cylinders=[len(A),len(B)],pairs=len(A)*len(B),containing=count,nearest_left=str(lo),nearest_right=str(hi),gap_width=str(hi-lo) if count==0 else None)))
