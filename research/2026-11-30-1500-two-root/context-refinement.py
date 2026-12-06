"""Compare two context presentations of the same tail language; no proof-mask transfer."""
import json,sys
from pathlib import Path
from collections import Counter
import numpy as np
from lookup import read
a,b,A,B=sys.argv[1:]
m,L,H,w,r,s=read(a); n,l,h,W,R,f=read(b)
assert (L,H,w,r)==(l,h,W,R)
assert set(n['forbidden'])<=set(m['forbidden'])
assert all(any(c in u for c in n['forbidden']) for u in m['forbidden'])
key=lambda n,w:(max((q[:i] for q in n['forbidden'] for i in range(len(q)) if w.endswith(q[:i])),key=len),len(w)%2,w[-2:])
ix={tuple(k):i for i,k in enumerate(n['geometry'])}; pm=[]
for i,(ctx,p,z) in enumerate(m['geometry']):
 rep=m['prototypes'][i];j=ix[key(n,rep)];pm.append(j)
 assert key(n,rep)[0]==max((q[:i] for q in n['forbidden'] for i in range(len(q)) if (ctx if len(ctx)>len(z) else z).endswith(q[:i])),key=len)
 S,X,Y=s[i]; F,U,V=f[j]
 # Equal endpoint boxes means the same normal-coordinate chart.
 assert X==U and Y==V,(i,j)
 assert F[0]<=S[0]<=S[1]<=F[1],(i,j)
 for k in '123':
  p0,p1=[not any(t in rep+k for t in n0['forbidden']) for n0 in (m,n)]
  assert p0==p1
  if not p0:continue
  i2=m['geometry'].index(list(key(m,rep+k)));j2=ix[key(n,rep+k)]
  assert key(n,m['prototypes'][i2])==tuple(n['geometry'][j2])
C=Counter(pm)
x=np.fromfile(A,dtype=np.uint8).reshape(len(s),len(s),H-L+1,len(w))
y=np.fromfile(B,dtype=np.uint8).reshape(len(f),len(f),H-L+1,len(w))
lift=y[np.asarray(pm)[:,None],np.asarray(pm)[None,:]]
print(json.dumps(dict(
    states=[len(s),len(f)],children_hist=Counter(C.values()),strict_shapes=sum(s[i][0]!=f[j][0] for i,j in enumerate(pm)),
    mask_popcounts=[int(x.sum()),int(y.sum())],lifted_coarse=int(lift.sum()),fine_only=int(((x==1)&(lift==0)).sum()),
    coarse_only=int(((x==0)&(lift==1)).sum()),note='Nonstationary masks at pinned completed passes, no closure or monotonicity claim.')))
