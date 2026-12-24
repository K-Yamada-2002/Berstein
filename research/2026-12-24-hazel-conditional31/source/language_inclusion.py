from pathlib import Path
from collections import deque
import json,sys
bans=tuple(json.load(open('Y.json'))['bans'])
prefixes={''}|{b[:i] for b in bans for i in range(1,len(b))}
trans={}
for p in prefixes:
 for ch in '123':
  s=p+ch
  if any(s.endswith(b) for b in bans):continue
  trans[p,ch]=max((q for q in prefixes if s.endswith(q)),key=len)
v=list(map(int,open('outY/chart').read().split()));N=v[0]
edges=[v[5+9*i:8+9*i] for i in range(N)]
root=('',(1<<N)-1)
prev={root:None};todo=deque([root]);missing=None
def mask_step(m,j):
 out=0
 while m:
  i=(m&-m).bit_length()-1;m^=1<<i
  z=edges[i][j]
  if z>=0:out|=1<<z
 return out
while todo:
 p,m=todo.popleft()
 for j,ch in enumerate('123'):
  if (p,ch)not in trans:continue
  z=trans[p,ch],mask_step(m,j)
  if z in prev:continue
  prev[z]=(p,m),ch
  if not z[1]:
   w=''
   while prev[z]:
    z,ch=prev[z];w=ch+w
   missing=w;todo.clear();break
  todo.append(z)
print(json.dumps(dict(prefixes=len(prefixes),states=N,paired_states=len(prev),missing=missing),indent=2))
if missing:
 assert all(b not in missing for b in bans)
 m=root[1]
 for ch in missing:
  mm=mask_step(m,int(ch)-1);print(ch,[i for i in range(N) if m>>i&1],'=>',[i for i in range(N) if mm>>i&1]);m=mm
