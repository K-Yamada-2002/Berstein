"""Determinant-grid contact search using owner's published DFS, bounded states.
Positive finite tests do not prove H. Misses are separately verified."""
from pathlib import Path
import sys,json
from fractions import Fraction
from graphs import inputs, roots, solve, det
from collections import Counter
model=[(g,o) for n,g,o in inputs() if n=='cp35'][0]
for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
 k=int(sys.argv[3]);limit=int(sys.argv[4]);n=m*m
 hs=sorted(roots(m,k),key=lambda h:(max(abs(h[0]-n),abs(h[1]),abs(h[2]),abs(h[3]-n)),h))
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
    print(json.dumps(dict(m=m,k=k,counts=counts,cost=cost,peak=peak,exceptions=exceptions,complete=False,total=len(hs),tested=len(seen))),flush=True)
    if '--stop' in sys.argv:raise SystemExit
 print(json.dumps(dict(m=m,k=k,counts=counts,cost=cost,peak=peak,exceptions=exceptions,complete=True,total=len(hs),tested=len(seen))),flush=True)
