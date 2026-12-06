"""Read the existing scope witness support and choose structurally varied rows."""
from pathlib import Path
import numpy as np,sys,json
source,out=sys.argv[1:];p=Path(out)
A=np.memmap(source,dtype='<u8',mode='r');U=np.memmap(source,dtype='u1',mode='r')
N,T=map(int,A[1:3]);base=(24+3*N)//8
assert (24+3*N)%8==0
k=base+1+int(A[base])+4
q=int(A[k]);k+=1+q
n=int(A[k]);k+=1
selected={};i=0
while i<n:
 a,m=map(int,A[k:k+2]);k+=m+2;i+=1
 if m<10:continue
 child=A[k-m:k]//(281*T)
 g=a//(281*T)
 # Canonical supports spread over several child geometries rarely come
 # from just one continuation word pair.
 if g not in selected and child.max()!=child.min()and len(np.unique(child))>=3:
  selected[g]=(a,m,len(np.unique(child)))
 if len(selected)>=190:break
mask=np.asarray(U[24:24+N]);assert mask.max()<=1
M=np.zeros(N,dtype='u1');chosen=list(selected.values())
for a,_,_ in chosen:assert mask[a];M[a]=1
M.tofile(p/'varied-demand.bin');mask.tofile(p/'varied-seed.bin')
(p/'sample-choices.json').write_text(json.dumps(chosen,indent=1)+'\n')
print(len(chosen))
