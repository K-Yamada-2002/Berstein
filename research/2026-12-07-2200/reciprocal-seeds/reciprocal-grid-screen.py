"""Check and count prospective exact left/right reciprocal-ratio proof orbits."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
for k in range(1,len(sys.argv),3):
 graph,alive,aff=sys.argv[k:k+3]
 with open(graph) as f:
  _,N,E,L,H,T,P,_=f.readline().split();N,E,L,H,T,P=map(int,(N,E,L,H,T,P))
  for _ in range(T):next(f)
  menu={tuple(map(int,next(f).split()))for _ in range(P)}
  assert len(menu)==P, (len(menu),P)
  sym=sum((b,a,c)in menu for a,b,c in menu)
  G=[tuple(map(int,next(f).split()))for i in range(H-L+2)]
 for k,(a,b) in enumerate(G,L):assert F(a,2**48)<=F(51,50)**k<=F(b,2**48)
 A=np.memmap(alive,mode='r',dtype='u1').reshape(N,N,H-L+1,T)
 B=None if aff=='-' else np.memmap(aff,mode='r',dtype='u1').reshape(A.shape)
 K=range(max(L,-H-1),min(H+1,-L));J=slice(K.start-L,K.stop-L)
 f0=fringe=both=single=carried=shared=total_direct=0
 for u in range(N):
  X=A[u,:,J,:];Y=A[:,u,J,:][:,::-1,:]
  f0+=np.count_nonzero(X)
  fringe+=np.count_nonzero(A[u]) - np.count_nonzero(X)
  both+=np.count_nonzero(X&Y)
  single+=np.count_nonzero(X&(1-Y))
  if B is not None:
   D=B[u,:,J,:];E=B[:,u,J,:][:,::-1,:]
   assert np.all(D<=X)
   total_direct+=np.count_nonzero(B[u])
   carried+=np.count_nonzero(D&(Y-E))
   shared+=np.count_nonzero(D&E)
 assert both%2==shared%2==0
 print(json.dumps(dict(states=N,original_grid=[L,H],symmetric_move_labels=sym,total_move_labels=P,true_pitch='51/50',
 reciprocal_bins=[K.start,K.stop-1],matched_selected=f0,matched_both=both,matched_one_sided=single,
 unmatched_selected=fringe,old_direct=total_direct if B is not None else None,
 duplicate_pair_direct_saving=shared//2 if B is not None else None,
 mirror_has_portable_proof=carried if B is not None else None,
 prospective_minimum_direct=total_direct-shared//2-carried if B is not None else None),default=int))
