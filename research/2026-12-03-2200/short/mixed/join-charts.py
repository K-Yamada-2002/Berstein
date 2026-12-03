"""Disjoint union of two independently valid tail charts.
The trial mask seeds only mixed pairs. No shifts or endpoint fitting.
Missing extension words are rejected, and the families' equal-factor
tags cannot collide. The move menu is a search restriction only.
"""
from pathlib import Path
import json,sys,numpy as np
def rd(stem):
 a=Path(stem+'.dat').read_text().splitlines();v=a[0].split();assert v[0]=='FREIMAN_DYADIC_GRAPH_V1';N,E,L,H,T,P,_,=map(int,v[1:])
 bands=a[1:T+1];pairs=[tuple(map(int,x.split()))for x in a[T+1:T+1+P]]
 p=T+1+P;grid=a[p:p+H-L+2];p+=len(grid);states=[]
 for i in range(N):
  n=int(a[p+1].split()[-1]);k=p+2+n;state=a[p:k];trans=a[k:k+E];p=k+E
  assert int(trans[0].split()[0])==i
  states.append((state,trans))
 assert p==len(a)
 j=json.loads(Path(stem+'.json').read_text())
 return (N,E,L,H,T,bands,grid,pairs,states,j)
a,b,out=sys.argv[1:];A=rd(a);B=rd(b)
assert A[2:7]==B[2:7]
L,H,T,band,grid=A[2:7]
N=A[0]+B[0]
X=list(dict.fromkeys(A[9]['ext']+B[9]['ext']))
assert X[0]==''
IX={x:i for i,x in enumerate(X)}
pairs={}
for r in (A,B):
 E=r[9]['ext']
 for x,y,t in r[7]:
  k=(IX[E[x]],IX[E[y]])
  pairs[k]=min(pairs.get(k,1),t)
P=[(x,y,k)for (x,y),k in sorted(pairs.items())]
p=[f'FREIMAN_DYADIC_GRAPH_V1 {N} {len(X)} {L} {H} {T} {len(P)} 0']+band+[' '.join(map(str,x))for x in P]+grid
g=[];prototypes=[];family=[];max_tag=0
for j,r in enumerate((A,B)):
 off=A[0] if j else 0
 tagoff=max_tag
 for i,(k,Z) in enumerate(r[8]):
  p+=k
  b=['-1']*len(X)
  for w,z in zip(r[9]['ext'],Z):
   u=list(map(int,z.split()))
   if u[0]<0:continue
   u[0]+=off
   if u[2]:u[2]+=tagoff;max_tag=max(max_tag,u[2])
   b[IX[w]]=' '.join(map(str,u))
  p+=b
  g.append([j,*r[9]['geometry'][i]])
  family.append(j)
  prototypes.append(r[9]['prototypes'][i])
meta=dict(A[9],geometry=g,prototypes=prototypes,ext=X,forbidden_by_side=[A[9]['forbidden'],B[9]['forbidden']],family=family)
Path(out+'.dat').write_text('\n'.join(p)+'\n');Path(out+'.json').write_text(json.dumps(meta,indent=2)+'\n')
mask=np.zeros((N,N,H-L+1,T),dtype='u1')
mask[:A[0],A[0]:,:,:]=1;mask[A[0]:,:A[0],:,:]=1
mask.tofile(out+'.seed.bin')
print(json.dumps(dict(states=N,extension_words=len(X),pairs=len(P),phase_seed=int(mask.sum()),mixed_only=True)))
