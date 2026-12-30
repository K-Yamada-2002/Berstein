"""Exact mandatory right-edge transport opportunity (not a closure proof).
If one digit is allowed, the physical parent cylinder set equals its only child.
Its width and normalized height coordinate are unchanged, sign flips, and the
new shape parameter is 1/(d+s). The chart shape coverage inequalities are
checked with Fractions. A direct donor-presence census alone cannot certify
any interval, since live donor cells are unclosed.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
import json,sys
v,k,ss=sys.argv[1:];k=int(k);ss=int(ss)
base=Path(f'lower{v}_true'); lines=(base/'chart').read_text().splitlines()
N,W,D,T,Q=map(int,lines[0].split());side=[list(map(int,r.split())) for r in lines[1:N+1]]
r=side[ss];edges=[(d,j)for d,j in enumerate(r[:3],1)if j>=0];assert len(edges)==1
d,j=edges[0];s=side[j];lo,hi=F(Q,d*Q+r[4]),F(Q,d*Q+r[3]);cl,ch=F(s[3],Q),F(s[4],Q);assert cl<=lo<=hi<=ch
requests=defaultdict(list);cells=[]
for line in (base/f'sparse{k}/trim.rows').open():
 row,m,*z=map(int,line.split());i,sj=divmod(row//W//2,N);sign=(row//W)%2;p=row%W
 if sj!=ss or not m:continue
 dr=((i*N+j)*2+(1-sign))*W+p
 requests[dr].append((row,z))
 cells.extend((row,a,dr) for a in z)
out={'state':ss,'digit':d,'child':j,'mapped_shape':[str(lo),str(hi)],'child_shape':[str(cl),str(ch)],'round':k,'failed_atoms':len(cells),'failed_rows':len(set(r for r,z,_ in cells)),'donors':len(requests),'sample':[]}
for step in [k-1,k]:
 hit=0;nr=0;miss=0;hits=set()
 with (base/f'sparse{step}/next.rows').open() as f:
  for i,line in enumerate(f):
   if i not in requests:continue
   nr+=1;x=list(map(int,line.split()));bands=list(zip(x[::2],x[1::2]))
   for row,z in requests[i]:
    for a in z:
     if any(l<=a<a+1<=u for l,u in bands):
      hit+=1;hits.add((row,a))
      if step==k and len(out['sample'])<12:out['sample'].append({'failed_row':row,'atom':a,'donor_row':i})
 assert nr==len(requests)
 out[f'present_on_round{step}']=hit
print(json.dumps(out,indent=2))
