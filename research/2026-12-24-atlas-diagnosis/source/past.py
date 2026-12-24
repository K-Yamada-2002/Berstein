"""Check exact rational shape witnesses against all admissible recent pasts.
Reverse r -> 1/r - d through chart incoming digit arcs, with final zero-menu
restrictions. A negative result excludes even paths from arbitrary initial
shape hulls for K digits, and every shorter path from the physical root."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import json,sys
R=list(map(int,Path(sys.argv[1]).read_text().split()));N,W,D,T,Q=R[:5];S=[R[5+9*i:5+9*(i+1)]for i in range(N)];e=R[5+9*N+W*T+1:];assert len(e)==2*N
menus=list(zip(e[:N],e[N:]));parents=[[]for _ in S];zero=[{i}for i in range(N)];H=[(F(s[3],Q),F(s[4],Q))for s in S]
for i,s in enumerate(S):
 for d,j in enumerate(s[:3],1):
  if j>=0:parents[j].append((i,d))
 for j in menus[i]:
  if j>=0:zero[j].add(i)
source=json.loads(Path(sys.argv[2]).read_text());roots=[]
for w,i in zip(source['pair'],map(int,sys.argv[3:5])):
 x=F(0)
 for d in w:x=1/(int(d)+x)
 roots.append((i,x))
roots=set(roots)
@lru_cache(None)
def past(i,x,k):
 if not H[i][0]<=x<=H[i][1]:return False
 if k==0:return True
 # Any exact short physical root history can terminate here.
 if any((j,x)in roots for j in zero[i]):return True
 if x<=0:return False
 for t in zero[i]:
  if not H[t][0]<=x<=H[t][1]:continue
  for j,d in parents[t]:
   if past(j,1/x-d,k-1):return True
 return False
for l in open(sys.argv[5]):
 r=json.loads(l)
 if not r['excluded']:continue
 g=r['row']//W//2;i,j=divmod(g,N);x,y=map(F,r['shapes']);depths=[]
 for a,b in zip((i,j),(x,y)):
  depths.append(next((k for k in range(1,21)if not past(a,b,k)),None))
 print(json.dumps(dict(row=r['row'],atom=r['atom'],state=[i,j],shapes=r['shapes'],first_excluded_past_depth=depths)),flush=True)
