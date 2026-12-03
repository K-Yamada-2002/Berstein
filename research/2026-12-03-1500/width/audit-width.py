"""Independent rational corner stress test for exact file width conversion."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import sys,json
u=1<<48
p=Path(sys.argv[1]+'.dat').read_text().splitlines()
m=json.loads(Path(sys.argv[1]+'.json').read_text())
N,E,L,H,T,P,G=map(int,p[0].split()[1:])
k=1+T+P+H-L+2
checks=0;moves=0
for i in range(N):
 w0,w1=(F(v,u) for v in map(int,p[k].split()))
 par,a,b,anchor,t=map(int,p[k+1].split());k+=2
 r0,r1=F(a,u),F(b,u)
 z=[tuple(F(v,u) for v in map(int,s.split())) for s in p[k:k+t]];k+=t
 lines=p[k:k+E];k+=E
 inp=list(map(int,lines[0].split()))[-2:]
 assert inp[0]==anchor
 for line in lines:
  o=list(map(int,line.split()))
  if o[0]<0:continue
  assert o[2]==0
  edge=o[-2:];ids=sorted(set(inp+edge));lo,hi=[F(v,u) for v in o[3:5]]
  idx={v:k for k,v in enumerate(ids)}
  for y in product(*(z[k] for k in ids)):
   x0,x1=(y[idx[i]] for i in inp);w=abs(x1-x0);assert w0<=w<=w1 and w>0
   z0,z1=(y[idx[i]] for i in edge)
   for r in (r0,(r0+r1)/2,r1):
    f=lambda x:x/(1+r*x)
    q=abs((f(z1)-f(z0))/(f(x1)-f(x0)))
    assert lo<=q<=hi,(i,o,lo,q,hi)
    checks+=1
  moves+=1
assert k==len(p)
print(json.dumps(dict(geometry=N,moves=moves,exact_cases=checks,kind='corner/midpoint stress, not whole proof')))
