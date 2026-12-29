"""Determinant-grid contact search using owner's published DFS, bounded states.
Positive finite tests do not prove H. Misses are separately verified."""
from pathlib import Path
import sys,json
from fractions import Fraction
from graphs import inputs, roots, solve, det
from collections import Counter
from math import gcd

model=[(g,o) for n,g,o in inputs() if n=='cp35'][0]
def candidates(m,R):
 n=m*m;h=int(R*n)
 for a in range(n-h,n+h+1):
  for b in range(-h,h+1):
   g=gcd(a,b)
   if n*n%g:continue
   p=a//g;c0=(-n*n//g*pow(b//g,-1,p))%p if p>1 else 0
   for c in range((c0+h)%p-h,h+1,p):
    d,r=divmod(n*n+b*c,a);assert r==0
    if abs(d-n)<=h and gcd(a,b,c,d)==1:yield a,b,c,d
for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
 k=Fraction(sys.argv[3]);limit=int(sys.argv[4]);n=m*m
 hs=sorted(candidates(m,k),key=lambda h:(max(abs(h[0]-n),abs(h[1]),abs(h[2]),abs(h[3]-n)),h))
 seen=set();counts=Counter();cost=peak=0;exceptions=[]
 for h in hs:
  if h in seen:continue
  a,b,c,d=h;inv=(d,-b,-c,a);assert det(h)==n*n and inv in hs
  seen.add(h);seen.add(inv);mult=1 if inv==h else 2
  status,num,path=solve(h,*model,limit);counts[status]+=mult;cost+=num;peak=max(peak,num)
  if status!='hit':
   radius=Fraction(max(abs(a-n),abs(b),abs(c),abs(d-n)),n)
   exceptions.append(dict(h=h,status=status,states=num,radius=str(radius),multiplicity=mult))
   if status=='miss':
    print(json.dumps(dict(m=m,k=str(k),counts=counts,cost=cost,peak=peak,exceptions=exceptions,complete=False,total=len(hs),tested=len(seen))),flush=True)
    if '--stop' in sys.argv:raise SystemExit
 print(json.dumps(dict(m=m,k=str(k),counts=counts,cost=cost,peak=peak,exceptions=exceptions,complete=True,total=len(hs),tested=len(seen))),flush=True)
