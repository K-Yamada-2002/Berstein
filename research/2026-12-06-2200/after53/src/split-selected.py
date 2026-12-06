"""Subdivide type 15 into 16 exact dyadic pieces; preserve the other types."""
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import sys,json
p,s,t,src,dst=map(Path,sys.argv[1:]);lines=(p/'candidate.dat').read_text().splitlines()
h=lines[0].split();n,_,L,H,T,*_=map(int,h[1:])
assert T==32
b=[tuple(map(int,z.split()))for z in lines[1:33]];assert all(e==f for (_,e),(f,_)in zip(b,b[1:]))
a,z=b[15];assert (z-a)%16==0
pieces=[(a+(z-a)*j//16,a+(z-a)*(j+1)//16)for j in range(16)]
new=b[:15]+pieces+b[16:];h[5]=str(len(new))
org=list(range(15))+[15]*16+list(range(16,32));assert len(new)==47
(t/'candidate.dat').write_text('\n'.join([' '.join(h)]+[' '.join(map(str,z))for z in new]+lines[33:])+'\n')
(t/'candidate.json').write_bytes((p/'candidate.json').read_bytes())
m=np.fromfile(s,np.uint8).reshape((n,n,H-L+1,T));y=np.take(m,org,axis=-1);y.tofile(t/'seed.bin')
d=json.loads(src.read_text());i=d['chain'][0]
i[6]=15;i[8]=17;i[7]=(i[4]*(H-L+1)+i[5]-L)*47+15
mask=bytearray(y.size);assert y.reshape(-1)[i[7]:i[7]+3].tolist()==[1,1,1]
mask[i[7]:i[7]+3]=b'\1'*3;(t/'demand.bin').write_bytes(mask);dst.write_text(json.dumps(d,indent=2)+'\n')
print(json.dumps(dict(states=n,types=47,proof_scope='projection only',retained_rows=int(y.sum()),subdivided=15,root_types=[15,17])))
