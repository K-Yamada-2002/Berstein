"""Exact local bridge/gap screen inside the one guarded exceptional window, not global spectrum."""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json,sys
R=json.loads(Path(sys.argv[1]).read_text()); W=json.loads(Path(sys.argv[2]).read_text())['bans']
def m(w):
 a,b,c,d=1,0,0,1
 for i in map(int,w): a,b,c,d=b,a+i*b,d,c+i*d
 return a,b,c,d
def apply(w,t):
 a,b,c,d=m(w);return (a*t+b)/(c*t+d)
def interval(w):
 return tuple(sorted(apply(w,t)for t in (Q(1,4),Q(4,5))))
def minus(x,y):return x[0]-y[1],x[1]-y[0]
def greedy(w,B,high,n=164):
 for _ in range(n):
  ds=[d for d in '123' if all(not ('3'+w+d).endswith(b)for b in B)]
  assert ds
  w+=(max if (len(w)%2==1)==high else min)(ds)
 return w
def cuts(k,B,n):
 pre,w=R[k]; t=pre+w*n
 top=interval(greedy(t,B,True)); rows=[]
 for j,d in enumerate(w):
  p=t+w[:j]
  ds=sorted((i for i in '123' if all(not ('3'+p+i).endswith(b)for b in B)),reverse=bool(len(p)%2))
  assert ds[0]==d
  if len(ds)<2:continue
  u=interval(greedy(p+d,B,False));v=interval(greedy(p+ds[1],B,True))
  assert u[0]>v[1]
  rows.append((j,top,u,v))
 return rows
side_lang=([b[::-1] for b in W],W)
limits=[]
for k,B,j in zip(('left','right'),side_lang,(2,3)):
 pre,w=R[k];t=pre+w*10
 C=max(map(len,B))
 assert len(t)>C and t[-C:]==(t+w)[-C:] and len(w)%2==0
 cand=[row for row in cuts(k,B,10) if row[0]==j][0]
 a,u,v=(interval(greedy(x,B,h)[len(t):])for x,h in [(t,True),(t+w[:j+1],False),(t+w[:j]+sorted((i for i in '123' if all(not ('3'+t+w[:j]+i).endswith(b)for b in B)),reverse=bool((len(t)+j)%2))[1],True)])
 gap=minus(u,v) if u[0]>v[1] else minus(v,u)
 bridge=minus(a,u) if a[0]>u[1] else minus(u,a)
 assert min(*bridge,*gap)>0
 bound=bridge[1]/gap[0]*max(Q(1),v[1]/a[0])
 p,q,c,d=m(w);D=(p-d)**2+4*q*c; n=isqrt(D*10**140);xs=(Q(n,10**70),Q(n+1,10**70))
 rho=tuple(sorted((2/(p+d+x))**2 for x in xs))
 limits.append(dict(period=w,phase=j,discriminant=D,rho=list(map(float,rho)),bridge_over_gap_upper=float(bound),exact_upper=str(bound)))
assert Q(limits[0]['exact_upper'])*Q(limits[1]['exact_upper'])<1
def add(x,y):return tuple(a+b for a,b in zip(x,y))
LL=[(n,*z)for n in range(16)for z in cuts('left',side_lang[0],n)]
RR=[(n,*z)for n in range(10)for z in cuts('right',side_lang[1],n)]
counter=0; gaprows=[]
for n,j,a,u,v in LL:
 for m0,j0,b,y,z in RR:
  low=3+max(add(a,z)[1],add(b,v)[1]); high=3+add(u,y)[0]
  if low>=high:continue
  counter+=1
  S=10**120; lowq=Q(1+(low*S).numerator//(low*S).denominator,S); highq=Q((high*S).numerator//(high*S).denominator,S)
  if lowq<highq:gaprows.append(dict(n=n,j=j,m=m0,k=j0,lower=str(lowq),upper=str(highq),width=float(high-low),center=float((low+high)/2)))
print(json.dumps(dict(limits=limits,screened_pairs=len(LL)*len(RR),nonempty_restricted_gaps=counter,
  gaps=gaprows,scope='The two one-sided exception languages only; the full spectra may fill all these gaps.'),indent=2))
