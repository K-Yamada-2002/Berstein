"""Warm exploratory mask: preserve old coordinates only when both anchors
and both extrema have identical dyadic enclosures; allow every atom otherwise.
This does not transfer a proof.
"""
import numpy as np
from pathlib import Path
from collections import Counter
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'bad2139'))
from lookup_local import read
base,raw,new=sys.argv[1:]
meta,L,H,bands,grid,A=read(base)
nmeta,M,J,nb,ng,B=read(new)
assert (L,H,bands,grid)==(M,J,nb,ng)
N=len(A);U=len(B);K=H-L+1;T=len(bands)
idx={tuple(k):i for i,k in enumerate(meta['geometry'])}
bad=meta['forbidden'];suffix=sorted({w[:t]for w in bad for t in range(len(w))},key=len,reverse=True)
keys=[]
st=[]
for i,w in enumerate(nmeta['prototypes']):
 j=idx[next(x for x in suffix if w.endswith(x)),len(w)%2,w[-2:]]
 same=A[j][1:]==B[i][1:]
 keys.append((i,j,same))
 st.append(dict(i=i,j=j,new=nmeta['geometry'][i],old=meta['geometry'][j],
                old_width=float(sum(A[j][2])-sum(A[j][1]))/2,new_width=float(sum(B[i][2])-sum(B[i][1]))/2,
                dyadic_anchor_same=A[j][1]==B[i][1],dyadic_extremum_same=A[j][2]==B[i][2]))
Q=np.fromfile(raw,dtype='u1').reshape(N,N,K,T)
V=np.ones((U,U,K,T),dtype='u1')
for a,b,A0 in keys:
 for c,d,B0 in keys:
  if A0 and B0:V[a,c]=Q[b,d]
V.tofile('seed.bin')
out={'states':U,'changed_states':sum(not s for _,_,s in keys),'adopted_atoms':int(V.sum()),
     'old_mask_pairs':sum(s for _,_,s in keys)**2,'reopened_pairs':U*U-sum(s for _,_,s in keys)**2,
     'mapping':st}
Path('seed-transfer.json').write_text(json.dumps(out,indent=2)+'\n')
print({k:v for k,v in out.items()if k!='mapping'})
