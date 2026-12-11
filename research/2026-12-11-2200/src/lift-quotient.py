"""Lift a Boolean quotient table to the full geometry for stock replay."""
import json,sys,numpy as np
from pathlib import Path
root,mask,output=sys.argv[1:];root=Path(root)
j=json.loads((root/'source-map.json').read_text());f=j['source_to_quotient'];n,q=len(f),j['states']
s=(root/'candidate.dat').open().readline().split();w=(int(s[4])-int(s[3])+1)*int(s[5])
a=np.memmap(mask,mode='r',dtype='u1',shape=(q,q,w))
assert a.max()==1
with open(output,'wb') as o:
 for i in f:
  for k in f:o.write(a[i,k].tobytes())
print(json.dumps({'quotient_rows':int(a.sum()),'source_states':n,'quotient_states':q,'full_bytes':n*n*w,'source_seed_restriction':False}))
