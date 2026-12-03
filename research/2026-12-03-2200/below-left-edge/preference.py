from pathlib import Path
from collections import defaultdict
import numpy as np,json,sys
r=Path(sys.argv[1]);src=Path(sys.argv[2]);old=json.loads(src.with_suffix('.json').read_text())
new=json.loads((r/'candidate.json').read_text());dst=r/'prefer.bin'
A=old['copied_base_states'];C=new['copied_base_states']
W='2121311131212';N=len(A)
oldbits=np.fromfile(sys.argv[3],dtype='u1').reshape(N,N,281,32)
base=np.zeros((60,60,281,32),dtype='u1')
for i,(x,_) in enumerate(A):
 for j,(y,_) in enumerate(A):base[x,y,:,:]|=oldbits[i,j,:,:]
if W in new['additional_bans']:
 ids={tuple(s):i for i,s in enumerate(A)};prefix=[W[:i]for i in range(len(W)-1,-1,-1)]
 idx=np.array([ids[i,next(t for t in prefix if s.endswith(t))]for i,s in C]);M=oldbits[idx[:,None],idx[None,:]]
else:
 idx=np.array([i for i,_ in C]);M=base[idx[:,None],idx[None,:]]
seed=np.fromfile(r/'mask.bin',dtype='u1').reshape(M.shape)
np.bitwise_and(M,seed,out=M)
M.tofile(dst);print(int(M.sum()))
