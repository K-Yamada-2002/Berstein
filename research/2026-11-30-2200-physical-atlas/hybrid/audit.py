"""Independent reconstruction of the hybrid graph's transitions and seed lift."""
from pathlib import Path
from fractions import Fraction as F
import json,sys,numpy as np
def read(p):
 m=json.loads(Path(p+'.json').read_text())
 a=iter(Path(p+'.dat').read_text().split())
 assert next(a)=='FREIMAN_DYADIC_GRAPH_V1'; T=2**48
 i=lambda:int(next(a)); b=lambda:(F(i(),T),F(i(),T))
 S,E,L,H,C,P,_=[i() for _ in range(7)]
 bands=[b()for _ in range(C)];pairs=[(i(),i(),i())for _ in range(P)]
 grid=[b()for _ in range(H-L+2)];rows=[]
 for s in range(S):
  w=b();par=i();sh=b();an=i();length=i();tails=[b()for _ in range(length)]
  edges=[]
  for z in range(E):
   c=i()
   edges.append(None if c<0 else (c,i(),i(),b(),b(),b(),i(),i()))
  rows.append((w,par,sh,an,tails,edges))
 assert next(a,None) is None
 return m,rows,set(pairs),L,H,C,bands,grid
old,fine,hyb,enabled,seed,demand=sys.argv[1:]
A,X,P,L,H,T,BS,G=read(old);B,Y,Q,a,b,t,bt,gt=read(fine);C,Z,R,u,v,c,ct,gg=read(hyb)
assert (L,H,T,BS,G)==(a,b,t,bt,gt)==(u,v,c,ct,gg)
n=len(X);N=len(Z);proj=C['projection'];E=A['ext'];FINE=B['ext'];ext=[tuple(q) for q in C['ext']]
assert proj[:n]==list(range(n)) and len(proj)==N
assert E==[u for u,j in ext if not j]
assert all(u and len(u)<=2 for u,j in ext if j)
assert len(R)==len(set(R)) and all((E.index(ext[i][0]),E.index(ext[j][0]),f) in P for i,j,f in R)
assert all((a,b,f) in R for a,b,f in P)
assert C['geometry'][:n]==A['geometry']
def mat(w):
 a,b,c,d=1,0,0,1
 for q in w[::-1]:a,b,c,d=c,d,a+int(q)*c,b+int(q)*d
 return a,b,c,d
def same_ends(s,t):return (s[4][s[3]],s[4][s[5][0][-1]])==(t[4][t[3]],t[4][t[5][0][-1]])
count=0;extras=0
for g,z in enumerate(Z):
 f=g>=n;s=C['fine_source'][g-n]if f else g
 source=Y[s]if f else X[s]
 assert z[:5]==source[:5] and same_ends(z,X[proj[g]])
 sk=C['geometry'][g]
 assert sk==(B if f else A)['geometry'][s]
 assert sk[0:2]==A['geometry'][proj[g]][0:2] and sk[2][-2:]==A['geometry'][proj[g]][2]
 W=(B if f else A)['prototypes'][s]
 for j,(w,alternative) in enumerate(ext):
  t=z[5][j];o=source[5][(FINE if f else E).index(w)]
  if t is None:
   assert o is None or alternative
   continue
  assert o is not None and t[1:]==o[1:]
  target=Z[t[0]]; raw=(Y if f else X)[o[0]]
  assert same_ends(target,raw)
  projection=proj[t[0]]
  assert C['geometry'][t[0]][:2]==(B if f else A)['geometry'][o[0]][:2]
  assert A['geometry'][projection][2]==(W+w)[-2:]
  assert not any(b in sk[0]+w for b in C['forbidden'])
  if not w:assert not alternative and t[0]==g
  elif alternative:
   assert int(enabled) and t[0]>=n
   assert C['geometry'][t[0]][2]==(W+w)[-3:]
   p,q,r,s=mat(w[::-1])
   vals=[(p*e+q)/(r*e+s)for e in z[2]]
   assert target[2][0]<=min(vals)<=max(vals)<=target[2][1]
   extras+=1
  else:
   assert t[0]<n
   assert target[2][0]<=raw[2][0]<=raw[2][1]<=target[2][1]
  count+=1
N=len(Z);B=H-L+1
m=np.fromfile(seed,dtype='u1').reshape(n,n,B,T);d=np.fromfile(demand,dtype='u1').reshape(n,n,B,T)
ids=np.array(proj)
g=m[ids[:,None],ids[None,:]].copy()
s=np.zeros_like(g);s[:n,:n]=d
g.tofile('lift.bin');s.tofile('root.bin')
print(json.dumps(dict(states=N,edges=count,refining_edges=extras,seed=int(g.sum()),roots=int(s.sum()),not_closed=True)))
