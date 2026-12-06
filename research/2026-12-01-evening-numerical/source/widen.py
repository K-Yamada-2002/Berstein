from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import json,sys
mode=sys.argv[1] if len(sys.argv)>1 else 'open'
p=Path('candidate.dat').read_text().splitlines();h=p[0].split();n,e,l,r,T,P=map(int,h[1:7])
old=range(l,r+2);new=range(-180,182);U=2**48
def iv(k):
 q=Q(51,50)**k*U
 return str(q.numerator//q.denominator)+' '+str(-((-q.numerator)//q.denominator))
s=1+T+P
assert p[s:s+len(old)]==list(map(iv,old))
h[3:5]=['-180','180']
Path('wide.dat').write_text('\n'.join([' '.join(h)]+p[1:s]+list(map(iv,new))+p[s+len(old):])+'\n')
m=json.load(open('candidate.json'));m['width']=180
Path('wide.json').write_text(json.dumps(m,indent=2)+'\n')
for src,dst,init in (('first-read.bin','wide-seed.bin',int(mode=='open')),('actual-lost.bin','wide-test.bin',0),('lower-demand.bin','wide-lower-demand.bin',0),('middle-demand.bin','wide-middle-demand.bin',0)):
 A=np.full((n,n,361,T),init,dtype='u1')
 o=np.fromfile(src,dtype='u1').reshape(n,n,len(old)-1,T)
 A[:,:,l+180:r+181]=o
 assert int(A[:,:,l+180:r+181].sum())==int(o.sum())
 A.tofile(dst)
print('atlas seam: original ratio grid and original child bits unchanged')
