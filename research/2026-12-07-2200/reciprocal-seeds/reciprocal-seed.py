"""Add only exact reciprocal left/right chart counterparts to a seed.

This is a candidate generator, not an independent verification result.
The resulting mask may have additions relative to its original seed.
"""
from fractions import Fraction as F
from hashlib import file_digest
from pathlib import Path
import json,sys,numpy as np
G,A,U=map(Path,sys.argv[1:4]);assert A.resolve()!=U.resolve()
with G.open() as f:
 magic,N,E,L,H,T,P,_=f.readline().split();N,E,L,H,T,P=map(int,(N,E,L,H,T,P))
 assert magic=='FREIMAN_DYADIC_GRAPH_V1'
 for _ in range(T):next(f)
 M={tuple(map(int,next(f).split()))for _ in range(P)}
 assert len(M)==P and all((b,a,k)in M for a,b,k in M)
 for k in range(L,H+2):
  l,h=map(int,next(f).split());assert F(l,2**48)<=F(51,50)**k<=F(h,2**48)
V=np.memmap(A,mode='r',dtype='u1').reshape(N,N,H-L+1,T)
W=np.memmap(U,mode='w+',dtype='u1',shape=V.shape)
keys=range(max(L,-H-1),min(H+1,-L));sl=slice(keys.start-L,keys.stop-L)
for i in range(N):
 assert np.max(V[i])<=1
 W[i]=V[i];W[i,:,sl,:]|=V[:,i,sl,:][:,::-1,:]
W.flush()
def sha(f):return file_digest(f.open('rb'),'sha256').hexdigest()
print(json.dumps(dict(sides=N,first_last=[L,H],original_rows=int(np.count_nonzero(V)),expanded_rows=int(np.count_nonzero(W)),
 graph_sha256=sha(G),old_mask_sha256=sha(A),expanded_mask_sha256=sha(U),status='untrusted seed'),indent=2))
