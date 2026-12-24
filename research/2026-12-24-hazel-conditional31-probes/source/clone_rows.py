import json
from pathlib import Path
A=json.load(open('conditional31-v2.json'));N=len(A);W=419
groups={i:[k for k,z in enumerate(A)if z['base']==i]for i in range(58)}
def transport(src,dst):
 with open(src)as f,open(dst,'w')as g:
  old=f.readlines();assert len(old)==58*58*2*W
  for i,a in enumerate(A):
   for j,b in enumerate(A):
    s=2*(a['base']*58+b['base'])*W
    g.writelines(old[s:s+2*W])
transport('oldonly.rows','oldonly70.rows')
transport('withnew.rows','withnew70.rows')
with open('missing58.txt')as f,open('missing70.txt','w')as g,open('mapping.txt','w')as h:
 for k,l in enumerate(f):
  r,t=map(int,l.split());q,s=divmod(r,W);a,b=divmod(q//2,58)
  for i in groups[a]:
   for j in groups[b]:
    rr=(2*(i*N+j)+q%2)*W+s
    print(rr,t,file=g);print(k,rr,t,file=h)
