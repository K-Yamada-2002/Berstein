"""Exact grid crop of a wider validated chart and aligned proof-mask projection."""
from pathlib import Path
from math import ceil,floor
from fractions import Fraction as F
import numpy as np,json,sys
src,dst,A,B,read,write=sys.argv[1:];A,B=int(A),int(B)
m=json.loads(Path(src+'.json').read_text());data=Path(src+'.dat').read_text().splitlines()
h=data[0].split(); S,L,H,T,P=map(int,[h[1],h[3],h[4],h[5],h[6]])
assert L<=A<B<=H
D=2**48;off=1+T+P;pitch=F(m['pitch'])
exact=lambda k:f'{floor(D*pitch**k)} {ceil(D*pitch**k)}'
assert data[off:off+H-L+2]==[exact(i) for i in range(L,H+2)]
h[3:5]=[str(A),str(B)];data[0]=' '.join(h)
data[off:off+H-L+2]=[exact(i) for i in range(A,B+2)]
Path(dst+'.dat').write_text('\n'.join(data)+'\n')
m['root']=[];m['grid_crop']=[A,B];Path(dst+'.json').write_text(json.dumps(m,indent=2)+'\n')
mask=np.fromfile(read,dtype=np.uint8).reshape(S,S,H-L+1,T)
mask[:,:,A-L:B-L+1,:].tofile(write)
