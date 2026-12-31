'''Independent exact normalized geometry at rational midpoint parameters.
Compute child ratio and exact affine offset,width jointly as Fractions,
then round only the final offset,width outward to a finer 2^56 grid.
'''
from fractions import Fraction as F
from pathlib import Path
import sys
p=Path(sys.argv[1]);Q=int(sys.argv[2]);q0=F(sys.argv[3]);it=iter(p.read_text().split());N,U=map(int,[next(it),next(it)]);D=2**56;S=[]
for i in range(N):
 name=next(it);a,b,l,h=[F(int(next(it)),U)for _ in range(4)];k=int(next(it));E=[]
 for j in range(k):E.append((int(next(it)),next(it),tuple(map(int,[next(it)for _ in range(4)]))))
 S.append((a,b,l,h,E))
def val(M,x):a,b,c,d=M;return(a*x+b)/(c*x+d)
def enc(x):assert 0<=x<=1;return (x*D).__floor__(),(x*D).__ceil__()
G=[]
for i,(a,b,l,h,E)in enumerate(S):
 r=(l+h)/2;A=lambda x:(x-a)/(b-a)*(1+r*b)/(1+r*x);V=[]
 for j,w,M in E+[(i,'-',(1,0,0,1))]:
  c,d,*_=S[j];u,v=sorted([val(M,c),val(M,d)]);u,v=A(u),A(v);assert 0<=u<v<=1;odd=0 if w in ('-','~')else len(w)%2;V.append((j,w,odd,u,v))
 G.append(V)
print(N,Q,D)
step=(1-2*q0)/Q
for i,L in enumerate(G):
 for j,R in enumerate(G):
  for s in range(2):
   for k in range(Q):
    q=q0+(2*k+1)*step/2;W=[]
    for ti,u,oi,a,b in L:
     for tj,v,oj,c,d in R:
      if u==v=='-':continue
      l,r=b-a,d-c;r0=q*r/((1-q)*l+q*r)
      if not q0<=r0<=1-q0:continue
      h=(r0-q0)/step;ql=max(0,h.__ceil__()-1);qh=min(Q-1,h.__floor__());assert ql<=qh
      if s:c,d=1-d,1-c
      off=(1-q)*a+q*c;wd=(1-q)*l+q*r
      cs=s^oi^oj
      for z in range(ql,qh+1):W.append(((((ti*N+tj)*2+cs)*Q+z),oi,*enc(off),*enc(wd)))
    print(len(W));
    for w in W:print(*w)
