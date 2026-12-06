from pathlib import Path
from fractions import Fraction as F
import json,sys
data,out,lower,upper,*sources=sys.argv[1:]
L,U=F(lower),F(upper)
n,e,l,h,t,p=map(int,Path(data).read_text().splitlines()[0].split()[1:7]);span=h-l+1
candidate=[]
for f in sources:
 for x in json.load(open(f)):
  a,b=F(x[0]),F(x[1]);candidate.append((a,b,tuple(x[2:8])))
R=[];x=U
while x>L:
 q=min((r for r in candidate if r[0]<x<=r[1]),key=lambda r:r[0])
 a,b,(p,q0,g,k,t0,t1)=q
 prev=max(a,L);i=(g*span+k-l)*t+t0
 R.append([str(prev),str(min(b,U)),p,q0,g,k,t0,i,t1]);x=prev
Path(out).write_text(json.dumps(dict(guard_floor=str(L),upper=str(U),reaches=str(U),chain=R),indent=2)+'\n')
print('exact geometric root union:',str(L),str(U),len(R),'grafts',sum(a[-1]-a[-3]+1 for a in R),'atoms')
