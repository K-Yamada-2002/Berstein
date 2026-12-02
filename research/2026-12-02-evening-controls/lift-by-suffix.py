import json,sys
from pathlib import Path
import numpy as np
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from lookup import read
old, new, base, out=sys.argv[1:]
a,L,H,T,G,A=read(old)
b,l,h,t,g,B=read(new)
assert (L,H,T,G,a['forbidden'])==(l,h,t,g,b['forbidden'])
ns=len(a['geometry']); nf=len(b['geometry'])
key={tuple(k):i for i,k in enumerate(a['geometry'])}; short=len(a['geometry'][0][-1])
m=[key[(q,p,s[-short:])] for q,p,s in b['geometry']]
for i,j in enumerate(m):
 (u,x,y),(v,z,w)=A[j],B[i]
 assert (x,y)==(z,w) and u[0]<=v[0]<=v[1]<=u[1],(a['geometry'][j],b['geometry'][i],u,v)
d=np.fromfile(base,dtype=np.uint8).reshape(ns,ns,H-L+1,len(T))
e=d[np.array(m)[:,None],np.array(m)[None,:]]
e.tofile(out)
print(json.dumps(dict(coarse=ns,fine=nf,old_atoms=int(d.sum()),new_atoms=int(e.sum()),sha256=sha256(e.tobytes()).hexdigest(),max_shape_width_ratio=max(float((v[0][1]-v[0][0])/(A[j][0][1]-A[j][0][0])) for j,v in zip(m,B)),mapping=m)))
