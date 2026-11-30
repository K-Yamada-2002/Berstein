"""Replace only the ratio corridor; retain exact interior rows and make boundary seeding explicit."""
from pathlib import Path
from math import floor,ceil
from fractions import Fraction as F
import sys,json,numpy as np
source,dest,N,seed,pad,output=sys.argv[1:]
N=int(N);pad=int(pad);assert pad in (0,1)
m=json.loads(Path(source+'.json').read_text())
A=Path(source+'.dat').read_text().splitlines()
_,S,_,L,H,T,P,_=A[0].split()
S,L,H,T,P=map(int,(S,L,H,T,P));D=2**48; p=F(m['pitch']); off=1+T+P
assert L==-H and N>=H
snap=lambda k:f'{floor(D*p**k)} {ceil(D*p**k)}'
assert A[off:off+H-L+2]==[snap(i) for i in range(L,H+2)]
a=A[0].split();a[3]=str(-N);a[4]=str(N)
A[0]=' '.join(a);A[off:off+H-L+2]=[snap(i) for i in range(-N,N+2)]
Path(dest+'.dat').write_text('\n'.join(A)+'\n')
m['root']=[];m['width']=N;Path(dest+'.json').write_text(json.dumps(m,indent=2)+'\n')
a=np.zeros((S,S,2*N+1,T),dtype='uint8')
if pad and 'state_block' in m:
  _,bend,end=m['state_block'];assert end==S
  a[:bend,bend:,:,:]=1
elif pad:a.fill(1)
a[:,:,N+L:N+H+1,:]=np.fromfile(seed,dtype='uint8').reshape(S,S,H-L+1,T)
a.tofile(output)
