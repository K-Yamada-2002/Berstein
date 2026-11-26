"""Each listed candidate root passed the independent binary semantics/rebinding audit."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
from roots import read,cfmat
m,L,H,bands,powers,rows=read(sys.argv[1])
mask=Path(sys.argv[2]).read_bytes()
assert len(mask)==len(rows)**2*(H-L+1)*len(bands)
def aff(w,iv):
    a,b,c,d=cfmat(w)
    return sorted((a*x+b)/(c*x+d) for x in iv)
out=[]
for r in m['root']:
    if not r or not r['bins']:continue
    A,B=r['l'],r['r'];s,t=divmod(r['geom'],len(rows))
    a=aff(A,rows[s][1]);b=aff(B,rows[t][1])
    c=aff(A,rows[s][2]);d=aff(B,rows[t][2])
    H0=[3+x+y for x,y in zip(a,b)]
    H1=[3+x+y for x,y in zip(c,d)]
    for k in r['bins']:
        ip=(r['geom']*(H-L+1)+k-L)*len(bands)
        for j,(u,v) in enumerate(bands):
            if not mask[ip+j]:continue
            l=(1-u)*H0[1]+u*H1[1]
            rgt=(1-v)*H0[0]+v*H1[0]
            if rgt<=l:continue
            assert rgt*rgt<20
            out.append((rgt-l,l,rgt,A,B,k,j,ip+j))
out.sort(reverse=True)
print('Provisional binary physical bands',len(out))
for w,l,r,a,b,k,j,o in out[:8]:
    print(float(w),float(l),float(r),a,b,k,j,o,str(l),str(r))
