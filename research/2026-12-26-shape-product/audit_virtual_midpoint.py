"""Exact independent depth-3 outer-hole checks at a sampled virtual cell.
No search/geometry verifier code imported; finite regular CF cylinders only."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import sys,json
chart,sample,G,S,mode=sys.argv[1:];G,S,mode=map(int,(G,S,mode))
lines=Path(chart).read_text().splitlines();N,W,D,T,Q=map(int,lines[0].split())
states=[list(map(int,l.split()))for l in lines[1:N+1]]
cuts=list(map(int,lines[N+1].split()));assert len(cuts)==W*T+1
partition=1
gx=G if mode!=2 else 1;gy=G if mode!=1 else 1
def Fw(M,x):
 a,b,c,d=M;return (a*x+b)/(c*x+d)
def norm(x,m,M,q):return (x-m)*(1+q*M)/((M-m)*(1+q*x))
@lru_cache(None)
def axis(i,p):
 st=states[i];q=F(st[3]+(st[4]-st[3])*p//S,Q);m0,m1,M0,M1=[F(x,Q)for x in st[5:9]]
 ans=[]
 def rec(j,mat,left):
  if not left:
   t=states[j];a,b=sorted((Fw(mat,F(t[5],Q)),Fw(mat,F(t[8],Q))))
   l=max(F(0),norm(a,m1,M1,q));h=min(F(1),norm(b,m0,M0,q));assert l<=h;ans.append((l,h));return
  a,b,c,d=mat
  for e,z in enumerate(states[j][:3],1):
   if z>=0:rec(z,(b,a+e*b,d,c+e*d),left-1)
 rec(i,(1,0,0,1),3)
 return ans
rows={}
for l in Path(sample).read_text().splitlines():
 r,a,b=map(int,l.split());assert 0<=r<2*N*N*W*G*G and 0<=a<b<=D
 rows.setdefault(r,[]).append((a,b))
n=nn=pairs=0
for r,runs in rows.items():
 base,sx,sy=r//(G*G),r//G%G,r%G;state,k=divmod(base,W);i,j=divmod(state//2,N);sign=state%2
 assert sx<gx and sy<gy
 px=(2*sx+1)*S//(2*gx);py=(2*sy+1)*S//(2*gy)
 lam=F(cuts[k*T+T//2],Q)
 X=axis(i,px);Y=axis(j,py)
 if sign:Y=[(1-h,1-l)for l,h in Y]
 U=[]
 for l,h in sorted(((a+lam*b)/(1+lam),(A+lam*B)/(1+lam))for a,A in X for b,B in Y):
  pairs+=1
  if U and l<=U[-1][1]:U[-1]=(U[-1][0],max(h,U[-1][1]))
  else:U.append((l,h))
 for a,b in runs:
  for k in range(a,b):
   assert not any(l<=F(k,D) and F(k+1,D)<=h for l,h in U),(r,k)
   n+=1
  nn+=1
print(json.dumps(dict(rows=len(rows),runs=nn,atoms=n,pairs=pairs,depth=3,status='pass')))
