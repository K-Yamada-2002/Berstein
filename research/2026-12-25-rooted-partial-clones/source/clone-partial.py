"""Retain all old digit paths, distinguish each zero-digit partial
restriction by the ordinary source's exact physical shape interval."""
from pathlib import Path
import json
p=Path('.')
v=list(map(int,(p/'old.chart').read_text().split()));N,W,D,T,Q=v[:5]
A=[v[5+9*i:5+9*(i+1)]for i in range(N)]
cuts=v[5+9*N:5+9*N+W*T+1];part=v[5+9*N+W*T+1:]
assert len(part)==N
G=(p/'old.geometry.mask').read_text().split()[1:]
assert len(G)==N
P=set(x for x in part if x>=0)
assert all(t<0 or t not in P for r in A for t in r[:3])
assert all(part[t]<0 for t in P)
normal=[i for i in range(N)if i not in P]
src=[i for i in normal if part[i]>=0]
M={i:k for k,i in enumerate(normal)}
C={i:k+len(normal)for k,i in enumerate(src)}
NN=len(normal)+len(src);assert NN<=100
old=normal+[part[i]for i in src]
origin=[-1]*len(normal)+src
R=[];partial=[]
for k,(i,s) in enumerate(zip(old,origin)):
 r=A[i].copy()
 if s>=0:
  assert A[i][3]<=A[s][3]<=A[s][4]<=A[i][4]
  r[3:5]=A[s][3:5]
 r[:3]=[M[t]if t>=0 else -1 for t in r[:3]]
 R.append(r);partial.append(C.get(i,-1)if s<0 else -1)
(p/'chart').write_text(' '.join(map(str,[NN,W,D,T,Q]))+'\n'+'\n'.join(' '.join(map(str,r))for r in R)+'\n'+' '.join(map(str,cuts))+'\n'+' '.join(map(str,partial))+'\n')
(p/'geometry.mask').write_text(str(NN)+'\n'+'\n'.join(G[i]for i in old)+'\n')
entries=json.loads((p/'old.root-bindings.json').read_text())
for e in entries:
 g,k=divmod(e['row'],W);a,b=divmod(g//2,N);e['row']=(2*(M[a]*NN+M[b])+g%2)*W+k
(p/'root-bindings.json').write_text(json.dumps(entries,indent=2)+'\n')
(p/'map.json').write_text(json.dumps(dict(old_states=N,new_states=NN,old=old,source=origin,normal=M,clone=C,W=W,D=D,T=T,Q=Q),indent=2)+'\n')
print('ordinary',len(normal),'partial clones',len(src),'states',NN,'root',entries)
