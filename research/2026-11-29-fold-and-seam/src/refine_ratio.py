from pathlib import Path
from fractions import Fraction as Q
from math import floor,ceil
from hashlib import sha256
import json,sys
orig,dest,seed,out=sys.argv[1:]
a=json.loads(Path(orig+'.json').read_text())
rows=Path(orig+'.dat').read_text().splitlines()
h=rows[0].split();lo,hi=map(int,h[3:5]);atoms,n=map(int,h[5:7])
p=1+atoms+n; B=hi-lo+1; D=2**48; P=Q(a['pitch']); C=(1+P)/2
def f(i):return P**(i//2)*(1 if i%2==0 else C)
def snap(x):return f'{floor(x*D)} {ceil(x*D)}'
assert rows[p:p+B+1]==[snap(P**i) for i in range(lo,hi+2)]
h[3]=str(2*lo);h[4]=str(2*hi+1);rows[0]=' '.join(h)
rows[p:p+B+1]=[snap(f(i)) for i in range(2*lo,2*hi+3)]
text='\n'.join(rows)+'\n';Path(dest+'.dat').write_text(text)
# Digit tags and shapes are unchanged; the midpoint is multiplicative
# so there are precisely two phase tables for relative factors.
rel=range(-2*B,2*B+1)
aux=[snap(f(k+d)/f(k+j)) for k in (0,1) for j in (0,1) for d in rel]
Path(dest+'.dat.ratio-grid').write_text(str(2*B)+'\n'+'\n'.join(aux)+'\n')
a['grid_mode']='exact_double';a['root']=[]
a['coarse_ratio_bins']=[lo,hi]
Path(dest+'.json').write_text(json.dumps(a,indent=2)+'\n')
r=Path(seed).read_bytes()
assert len(r)==int(h[1])**2*B*atoms and set(r)<={0,1}
new=b''.join(r[j:j+atoms]*2 for j in range(0,len(r),atoms));Path(out).write_bytes(new)
print('split ratio cells',B,2*B,'seed rows',r.count(1),new.count(1),'DAT',sha256(text.encode()).hexdigest())
