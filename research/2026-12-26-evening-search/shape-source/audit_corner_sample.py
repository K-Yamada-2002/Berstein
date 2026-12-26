"""Independent exact finite outer-hole diagnostic on a fixed sample of
deleted G1 row atoms. A pass rules out this uniform sample rectangle,
never an unrestricted spectral point."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import sys,json,random
chart,deleted=sys.argv[1:]
L=Path(chart).read_text().splitlines();N,W,D,T,Q=map(int,L[0].split());st=[list(map(int,l.split())) for l in L[1:N+1]]
cuts=list(map(int,L[N+1].split()))
@lru_cache(None)
def axis(i,s):
 row=st[i];q=F(row[3]+(row[4]-row[3])*s//2,Q);m0,m1,M0,M1=map(lambda t:F(t,Q),row[5:9])
 def normal(x,m,M):return (x-m)*(1+q*M)/((M-m)*(1+q*x))
 out=[]
 def recur(j,mat,n):
  a,b,c,d=mat
  if n==0:
   k=st[j];xx=[F(k[5],Q),F(k[8],Q)];lo,hi=sorted((a*x+b)/(c*x+d)for x in xx)
   l=max(F(0),normal(lo,m1,M1));h=min(F(1),normal(hi,m0,M0));assert l<=h;out.append((l,h));return
  for v,t in enumerate(st[j][:3],1):
   if t>=0:recur(t,(b,a+v*b,d,c+v*d),n-1)
 recur(i,(1,0,0,1),3);return out
rows={}
for l in Path(deleted).read_text().splitlines():
 r,a,b=map(int,l.split());rows.setdefault(r,[]).append((a,b))
keys=sorted(rows);rng=random.Random(20261226);chosen=rng.sample(keys,min(512,len(keys)))
samples=[(1,1,T//2)]+[(a,b,t)for a in (0,2)for b in (0,2)for t in (0,T)]
hits=[0]*len(samples);remaining=[];pairs=0
for r in chosen:
 a,b=rng.choice(rows[r]);z=(a+b-1)//2;g,k=divmod(r,W);i,j=divmod(g//2,N);sign=g%2
 found=False
 for n,(x,y,t)in enumerate(samples):
  X,Y=axis(i,x),axis(j,y)
  if sign:Y=[(1-b,1-a)for a,b in Y]
  lam=F(cuts[k*T+t],Q)
  U=[]
  for l,h in sorted(((a+lam*b)/(1+lam),(A+lam*B)/(1+lam))for a,A in X for b,B in Y):
   pairs+=1
   if U and l<=U[-1][1]:U[-1]=(U[-1][0],max(U[-1][1],h))
   else:U.append((l,h))
  if not any(l<=F(z,D) and F(z+1,D)<=h for l,h in U):
   hits[n]+=1;found=True;break
 if not found:remaining.append((r,z))
print(json.dumps(dict(rows=len(rows),tested=len(chosen),excluded=sum(hits),unresolved=len(remaining),by_sample=hits,pairs=pairs,depth=3),indent=2))
