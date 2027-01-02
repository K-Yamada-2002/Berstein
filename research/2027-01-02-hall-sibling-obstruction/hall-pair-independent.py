"""Independent exact necessary check of a sibling leaf pair.
Literal words, not supplied matrices; exact fractions and direct
normalized lengths at r=0 and r=1."""
from fractions import Fraction as F
from itertools import combinations
import json,sys
lines=open(sys.argv[1]).read().splitlines();scale=int(lines[0].split()[1]);_,a,b,*_=lines[1].split();a,b=F(int(a),scale),F(int(b),scale)
C=[]
for line in lines[2:]:
 _,w,*_=line.split()
 def cf(x):
  for d in reversed(w):x=1/(int(d)+x)
  return x
 u,v=sorted([cf(a),cf(b)]);C.append((u,v,w))
C.sort()
def norm(x,r):return (x-a)*(1+r*b)/((b-a)*(1+r*x))
v=[]
for (l,h,w),(c,d,t) in combinations(C,2):
 assert h<c
 # Left ratio maximum at r=1; right ratio maximum at r=0.
 # These are individually optimistic, not jointly achievable in general.
 left=(norm(h,1)-norm(l,1))/(norm(c,1)-norm(h,1))
 right=(norm(d,0)-norm(c,0))/(norm(c,0)-norm(h,0))
 v.append((min(left,right),w,t))
best=max(v)
print(json.dumps(dict(menu=len(C),pairs=len(v),max_upper=str(best[0]),max_upper_float=float(best[0]),best_pair=list(best[1:]),passes=[list(x[1:])+[str(x[0])]for x in v if x[0]>=1]),indent=2))
