"""Mixed-tail candidate: keep the two incomparable safe backgrounds separate.
No claim of closure. The two components of the chart must never communicate.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from bisect import bisect_right
import sys,json
R=Path(sys.argv[1]);P=Path(sys.argv[2]);P.mkdir(exist_ok=True);sys.path.insert(0,str(R/'research/2026-12-20-width'))
from chart import Chart,UNIT,ratio_cuts
from verify import Binding,inward
xs=json.load(open(sys.argv[3]));A=xs[1]['bans'];B=xs[0]['bans'];W,D=80,192;scale='2.42';C=[Chart(a,W,D,scale,memory=1,group='23+12')for a in (A,B)];off=C[0].n;N=sum(c.n for c in C);rows=[]
for c,shift in zip(C,(0,off)):
 def move(t):return t+shift if t>=0 else -1
 for i,(e,s,h)in enumerate(zip(c.edges,c.shapes,c.ends)):
  rows.append((tuple(move(t)for t in e),s,h,move(c.partial[i]),move(c.second[i])))
assert all((i<off)==(t<off) for i,(e,s,h,p,q)in enumerate(rows)for t in e+(p,q)if t>=0)
with (P/'chart').open('w')as f:
 print(N,W,D,64,UNIT,file=f)
 for e,s,h,p,q in rows:print(*e,*s,*h,file=f)
 print(*ratio_cuts(W,64,scale),file=f);print(*[p for e,s,h,p,q in rows],file=f);print(*[q for e,s,h,p,q in rows],file=f)
with (P/'full.rows').open('w')as f:
 for i in range(N):
  for j in range(N):f.write((f'0 {D}\n' if (i<off)!=(j<off) else '\n')*(2*W))
class Dummy:
 def __init__(self,c):self.c=c
 def __len__(self):return self.c.n**2*2*W
 def __getitem__(self,i):return f'0 {D}'
items=[]
for c,shift in zip(C,(0,off)):
 b=Binding(c,Dummy(c));vals=[]
 for n in range(3,7):
  for x in product('123',repeat=n):
   w=''.join(x)
   try:i,p,m,M,u=b.side(w)
   except AssertionError:continue
   vals.append((w,i+shift,p,m,M,u,float(m[0]),float(M[1]),float(u[0])))
 items.append(vals)
T=F('4.311899782449943131');low=F('4.310024232489481490');cuts=ratio_cuts(W,1,scale);found=[]
for x in items[0]:
 for y in items[1]:
  if x[6]+y[6]+3>float(T) or x[7]+y[7]+3<float(T):continue
  if min(x[8],y[8])/max(x[8],y[8])<.09:continue
  a,b=(x,y)if x[5][0]>=y[5][0]else(y,x)
  w,i,p,m,M,u,*_=a;v,j,q,l,L,t,*_=b
  rho0,rho1=t[0]/u[1],t[1]/u[0]
  k=bisect_right(cuts,rho0*UNIT)-1
  if k==W:k-=1
  if not 0<=k<W or rho1>F(cuts[k+1],UNIT):continue
  row=(2*(i*N+j)+(p^q))*W+k
  lo,hi=3+m[1]+l[1],3+M[0]+L[0]
  if not lo<T<hi:continue
  z=int((T-lo)/(hi-lo)*D)
  lo1=3+((D-z)*(m[1]+l[1])+z*(M[1]+L[1]))/D
  hi1=3+((D-z-1)*(m[0]+l[0])+(z+1)*(M[0]+L[0]))/D
  if low<lo1<T<hi1:
   atom=D-z-1 if p else z
   found.append((T-lo1,dict(pair=[x[0],y[0]],row=row,atom=atom,band=[inward(lo1,True),inward(hi1,False)],ratio=[str(rho0),str(rho1)])))
found.sort(key=lambda x:x[0],reverse=True);out=[z for _,z in found[:20]];print('N',N,'split',off,'roots',len(found));json.dump(dict(A=A,B=B,W=W,D=D,N=N,split=off,roots=out),open(P/'config.json','w'),indent=2)
