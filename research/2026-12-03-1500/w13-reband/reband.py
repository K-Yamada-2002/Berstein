"""Split a few height atoms indicated by exact one-step diagnostics.
Input masks are inherited on all child atoms. No closure transfer claim.
"""
from fractions import Fraction as F
from pathlib import Path
import sys,json
import numpy as np
stem,mask,tag,*args=sys.argv[1:]
q=Path(stem+'.dat').read_text().splitlines()
h=q[0].split();T=int(h[5]);D=1<<48
A=[tuple(map(int,l.split()))for l in q[1:T+1]]
old=[a for a,b in A]+[A[-1][-1]]
def cut(s):
 f=F(s);return round(D*f)
orig=sorted(set(old+list(map(cut,args))))
assert orig[0]==0 and orig[-1]==D and len(orig)<=65
B=list(zip(orig,orig[1:]))
h[5]=str(len(B));q[0]=' '.join(h);q[1:T+1]=[f'{a} {b}'for a,b in B]
f=Path(tag+'.dat')
f.write_text('\n'.join(q)+'\n')
m=json.loads(Path(stem+'.json').read_text())
m['source_atomic_bands']=m['atomic_bands'];m['atomic_bands']=B
m['added_cut_locations']=args
Path(tag+'.json').write_text(json.dumps(m,indent=2)+'\n')
Q=np.fromfile(mask,dtype='u1').reshape(-1,T)
src=[next(i for i,(l,r) in enumerate(A) if l<=a<b<=r)for a,b in B]
Q[:,src].copy(order='C').tofile(tag+'.seed.bin')
print(json.dumps({'from':T,'to':len(B),'source_of_child':src,'cut_locations':args}))
