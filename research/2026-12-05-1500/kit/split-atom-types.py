"""Bisect normalized atoms with high measured unresolved pressure."""
import json,struct,sys
from pathlib import Path
import numpy as np
source,checkpoint,target=sys.argv[1:]
o=Path(target);o.mkdir(exist_ok=True)
x=Path(source+'.dat').read_text().splitlines()
h=x[0].split()
n,e,L,H,T,P,_=map(int,h[1:]);W=H-L+1
assert T==32
B=[list(map(int,s.split()))for s in x[1:1+T]]
assert all(l<h for l,h in B) and all(b==c for (a,b),(c,d)in zip(B,B[1:]))
with Path(checkpoint).open('rb')as f:
 magic,N,t=struct.unpack('<3Q',f.read(24))
 assert magic==0x53434f5045303031 and N==n*n*W*T and t==T
 live=np.fromfile(f,np.uint8,count=N).reshape(n,n,W,T)
 pending=np.fromfile(f,np.uint8,count=N).reshape(n,n,W,T)
 done=np.fromfile(f,np.uint8,count=N).reshape(n,n,W,T)
 r=struct.unpack('<Q',f.read(8))[0]
 root_types={int(k%T) for k in np.fromfile(f,'<u8',count=r)}
weights=np.sum(live&pending&~done,axis=(0,1,2))
priority=sorted(range(T),key=lambda k:(-int(weights[k]),k))
S=set(priority[:18])|root_types
nb=[];org=[]
for i,(a,b) in enumerate(B):
 if i in S:
  assert (a+b)%2==0
  nb.extend([(a,(a+b)//2),((a+b)//2,b)]);org.extend([i,i])
 else:
  nb.append((a,b));org.append(i)
assert len(nb)<=64
h[5]=str(len(nb))
(o/'candidate.dat').write_text('\n'.join([' '.join(h)]+[' '.join(map(str,t))for t in nb]+x[1+T:])+'\n')
meta=json.load(open(source+'.json'));meta.update(experimental_inner_subdivision=True,atomic_bands=nb,coarse_type_index=org)
(o/'candidate.json').write_text(json.dumps(meta,indent=2)+'\n')
dims=(n,n,W,len(nb))
np.ones(dims,np.uint8).tofile(o/'seed.bin')
np.take(done&live,org,axis=-1).tofile(o/'preference.bin')
print(json.dumps(dict(states=n,types=len(nb),refined=sorted(S),root_types=sorted(root_types),unresolved_distribution=list(map(int,weights)))))
