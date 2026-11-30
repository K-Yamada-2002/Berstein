from pathlib import Path
import numpy as np,json
D=json.loads(Path('control.json').read_text());N=len(D['geometry']);assert N==48
M=json.loads(Path('../mode/candidate.json').read_text());assert M['geometry']==D['geometry'][:32]
def arr(s,n):return np.fromfile(s,dtype='u1').reshape(n,n,381,32)
seed=np.ones((48,48,381,32),dtype='u1')
root=np.zeros_like(seed);group=np.zeros_like(seed)
old=arr('../mode/pass4.bin',32);seed[:32,:32]=old
root[:32,:32]=arr('../mode/pass4.demand.bin',32)
s=arr('../modal-word/sample.bin',32);group[:32,:32]=s&old
group|=root
seed.tofile('lift.bin');root.tofile('root.bin');group.tofile('group.bin')
print({'active_seed':int(seed.sum()),'sample':int(group.sum()),'roots':int(root.sum())})
