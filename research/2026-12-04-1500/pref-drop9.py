from pathlib import Path
import numpy as np,json
A=json.loads(Path('base/candidate.json').read_text())
B=json.loads(Path('drop9/candidate.json').read_text())
bans=B['forbidden']; pref=sorted({w[:i] for w in bans for i in range(len(w))},key=lambda w:(-len(w),w))
C={tuple(s):i for i,s in enumerate(B['base_geometry'])}
D=np.fromfile('base/adopted.bin',dtype='u1').reshape(len(A['geometry']),len(A['geometry']),281,32)
M=np.zeros((len(C),len(C),281,32),dtype='u1')
P=[C.get((next(p for p in pref if s.endswith(p)),r,t)) for s,r,t in A['geometry']]
for i,a in enumerate(P):
 for j,b in enumerate(P):
  if a is not None and b is not None:M[a,b]|=D[i,j]
J=[i for i,_ in B['copied_base_states']]
Y=M[np.array(J)[:,None],np.array(J)[None,:]]
Y.tofile('drop9/pref.bin');print(dict(mapped=sum(i is not None for i in P),preferred=int(Y.sum())))
