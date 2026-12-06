from pathlib import Path
from collections import Counter
import numpy as np,json,sys
u,m=map(Path,sys.argv[1:3])
M=json.loads(m.read_text());K=M.get('copied_base_states',[(i,'')for i in range(len(M['geometry']))])
A=np.memmap(u,dtype='u1',mode='r');H=A[:24].view('<u8')
assert int(H[0])==0x53434f5045303031
N,T=map(int,H[1:]);n=len(K);B=N//(n*n*T)
assert B==281
a,p,d=(A[24+i*N:24+(i+1)*N]for i in range(3))
U=np.flatnonzero(a&p&~d)
G=U//T//B;Z=U//T%B-140
lr=np.stack((G//n,G%n))
bands=Counter((int(z//20)*20)for z in Z)
shapes=Counter((K[int(x)][1],K[int(y)][1])for x,y in lr.T)
worst=Counter(map(int,G)).most_common(5)
print(json.dumps(dict(done=int(d.sum()),pending_live=len(U),pending_geometries=len(set(G)),
 ratio_block_tops=bands.most_common(5),extra_suffix_pairs=shapes.most_common(8),
 busiest=[(g,int(c),K[g//n],K[g%n])for g,c in worst])))
