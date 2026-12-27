"""Exact finite outer exclusion of selected *pending* row atoms.
Checks one admissible support parameter at a time; this is not a global spectral gap.
Use exact Fraction arithmetic and interval union restricted to the requested atom."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from functools import lru_cache
from bisect import bisect_left
import struct,json,random,sys,time
chart,seed,support=sys.argv[1:4]
L=Path(chart).read_text().splitlines(); N,W,D,T,Q=map(int,L[0].split());st=[list(map(int,l.split())) for l in L[1:N+1]];cuts=list(map(int,L[N+1].split()))
s=Path(support).read_text().splitlines();n,S=map(int,s[0].split());assert n==N
sup=s[1:]
def q(i,k):return F(st[i][3]+(st[i][4]-st[i][3])*k//S,Q)
@lru_cache(maxsize=1024)
def axis(i,k,depth):
 ratio=q(i,k); row=st[i];m0,m1,M0,M1=map(lambda t:F(t,Q),row[5:9])
 def normal(x,m,M):return (x-m)*(1+ratio*M)/((M-m)*(1+ratio*x))
 out=[]
 def rec(j,a,b,c,d,n):
  if not n:
   l,h=sorted((a*x+b)/(c*x+d)for x in (F(st[j][5],Q),F(st[j][8],Q)))
   l=max(F(0),normal(l,m1,M1));h=min(F(1),normal(h,m0,M0));assert l<=h;out.append((l,h));return
  for x,t in enumerate(st[j][:3],1):
   if t>=0:rec(t,b,a+x*b,d,c+x*d,n-1)
 rec(i,1,0,0,1,depth)
 # union; overlapping outward intervals are safe to combine
 U=[]
 for a,b in sorted(out):
  if U and a<=U[-1][1]:U[-1]=(U[-1][0],max(U[-1][1],b))
  else:U.append((a,b))
 return U
def exclude(r,z,x,y,kk,d):
 g,k=divmod(r,W);i,j=divmod(g//2,N);sign=g%2;lam=F(cuts[k*T+kk],Q)
 X=axis(i,x,d);Y=axis(j,y,d)
 if sign:Y=[(1-b,1-a)for a,b in Y[::-1]]
 l=F(z,D);h=F(z+1,D);lo=l*(1+lam);hi=h*(1+lam)
 out=[];end=[b for a,b in Y]
 for a,b in X:
  start=bisect_left(end,(lo-b)/lam)
  for c,e in Y[start:]:
   if a+lam*c>hi:break
   out.append((max(lo,a+lam*c),min(hi,b+lam*e)))
 u=lo
 for a,b in sorted(out):
  if a>u:return (u+a)/(2*(1+lam))
  u=max(u,b)
  if u>=hi:return None
 return (u+hi)/(2*(1+lam))

from hashlib import sha256
H=sha256();rows=0;atoms=0;start=time.monotonic()
for line in Path(sys.argv[4]).read_text().splitlines():
 r,l,h,x,y,t,d=map(int,line.split());g,k=divmod(r,W);i,j=divmod(g//2,N)
 def valid(i,k):return (k>0 and sup[i][k-1]=='1')or(k<S and sup[i][k]=='1')
 assert valid(i,x)and valid(j,y) and 0<=t<=T and 0<=l<h<=D
 for z in range(l,h):
  v=exclude(r,z,x,y,t,d)
  assert v is not None,(r,z,x,y,t,d)
  assert F(z,D)<v<F(z+1,D)
  H.update(f'{r} {z} {x} {y} {t} {d} {v}\n'.encode());atoms+=1
 rows+=1
 if rows%512==0:print('checked',rows,'atoms',atoms,'seconds',time.monotonic()-start,flush=True,file=sys.stderr)
print(json.dumps(dict(records=rows,atoms=atoms,witness_hash=H.hexdigest(),status='pass',seconds=time.monotonic()-start)))
