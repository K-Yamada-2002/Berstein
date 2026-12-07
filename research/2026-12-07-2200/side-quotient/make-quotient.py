"""Fold congruent sides; use intersection seed so lifting never adds source bits."""
from pathlib import Path
from hashlib import file_digest
import json,sys,runpy,numpy as np
M=runpy.run_path('quotient-screen.py',run_name='quotient_functions')
read,quotient=M['read'],M['quotient']
base,mask,demand,out=sys.argv[1:]
read0=quotient(base);Q=read0['new_states']
hd,raw,sides,meta=read(base)
N,e,L,H,T,P=map(int,hd[1:7]);stride=(H-L+1)*T
M0=np.arange(N,dtype=np.int32)
for G in read0['merged_classes']:
 for i in G:M0[i]=G[0]
ids={k:i for i,k in enumerate(sorted(set(M0)))}
blocks=np.array([ids[k] for k in M0],dtype=np.int32)
assert max(blocks)+1==Q
take=np.array(sorted(ids),dtype=np.int32)
hd[1]=str(Q);hd[-1]=str(blocks[int(hd[-1])])
rows=[' '.join(hd),*raw]
for i in take:
 h,e0=sides[i];rows.extend(h)
 rows.extend('-1' if v is None else f'{blocks[v[0]]} {v[1]}' for v in e0)
p=Path(out);p.mkdir(parents=True,exist_ok=True)
(p/'candidate.dat').write_text('\n'.join(rows)+'\n')
(p/'source-map.json').write_text(json.dumps(dict(source_states=N,states=Q,representatives=take.tolist(),source_to_quotient=blocks.tolist()),indent=2)+'\n')
a=np.memmap(mask,mode='r',dtype='u1').reshape(N,N,stride)
b=np.memmap(demand,mode='r',dtype='u1').reshape(N,N,stride)
Y=np.memmap(p/'projected.bin',mode='w+',dtype='u1',shape=(Q,Q,stride));Y[:]=1
D=np.memmap(p/'demand.bin',mode='w+',dtype='u1',shape=(Q,Q,stride));D[:]=0
U=np.zeros((Q,Q,stride),dtype='u1')
for i,s in enumerate(blocks):
 for j,t in enumerate(blocks):
  assert np.all(b[i,j]<=a[i,j]) and np.all(a[i,j]<=1)
  Y[s,t]&=a[i,j];U[s,t]|=a[i,j];D[s,t]|=b[i,j]
Y.flush();D.flush()
missing=np.count_nonzero(D>Y)
read0.update(source_rows=int(np.count_nonzero(a)),intersection_rows=int(np.count_nonzero(Y)),union_rows=int(np.count_nonzero(U)),demand_rows=int(np.count_nonzero(D)),demand_removed=int(missing))
for f in ('candidate.dat','source-map.json','projected.bin','demand.bin'):
 read0[f+'_sha256']=file_digest((p/f).open('rb'),'sha256').hexdigest()
print(json.dumps(read0,indent=2))
assert not missing
