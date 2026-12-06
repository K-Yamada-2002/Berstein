from pathlib import Path
import numpy as np,json,sys
q=Path(sys.argv[1])
A=json.loads(Path('base/candidate.json').read_text())['copied_base_states']
B=json.loads((q/'candidate.json').read_text())['copied_base_states']
D=np.fromfile('base/adopted.bin',dtype='u1').reshape(len(A),len(A),281,32)
V=np.zeros((60,60,281,32),dtype='u1')
for i,(a,_) in enumerate(A):
 for j,(b,_) in enumerate(A):V[a,b]|=D[i,j]
J=np.array([i for i,_ in B]);V[J[:,None],J[None,:]].tofile(q/'pref.bin')
