import numpy as np, sys,json
from pathlib import Path
buf,chart=sys.argv[1:]
h=Path(chart).open().readline().split(); S,L,H,T=map(int,[h[1],h[3],h[4],h[5]])
assert L==-H
# Bin k is between k and k+1, so bins k=-H,...,H-1 reflect
# via -k-1. The final bin H has no symmetric mate.
x=np.fromfile(buf,dtype=np.uint8).reshape(S,S,H-L+1,T)
base=x[:,:,:-1,:];m=base.transpose(1,0,2,3)[:,:,::-1,:]
a=base.sum(dtype=np.int64); y=np.logical_and(base,m).sum(); e=x[:,:,-1,:].sum()
print(json.dumps(dict(S=S,total=int(a+e),internal=int(a),unpaired_right=int(e),
 mirror_extra=int(a-y),asymmetric_entries=int(2*(a-y)))))
