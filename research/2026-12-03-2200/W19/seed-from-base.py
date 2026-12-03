from pathlib import Path
import numpy as np,json,sys
L=json.loads(Path('../orig/candidate.json').read_text())['copied_base_states']
R=json.loads(Path('candidate.json').read_text())['copied_base_states']
n=len(L);N=len(R);u=281*32
p=np.memmap(sys.argv[1],dtype='u1',mode='r',offset=24+n*n*u,shape=(2,n,n,u))
q=p[0]|p[1]
z=np.zeros((60,60,u),dtype='u1')
for i,(a,_) in enumerate(L):
 for j,(b,_) in enumerate(L):
  z[a,b]|=q[i,j]
K=np.memmap('mask.bin',dtype='u1',mode='r',shape=(N,N,u))
pre=Path('preference.bin')
with pre.open('wb') as out:
 for i,(a,_) in enumerate(R):
  for j,(b,_) in enumerate(R):
   out.write((z[a,b]&K[i,j]).tobytes())
print(json.dumps({'base_seen_atoms':int(z.sum()),'seed_preferred':int(np.memmap(pre,dtype='u1',mode='r').sum())}))
