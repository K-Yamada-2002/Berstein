"""Keep all depth-four pairs, and selected depth-six pairs by word continuants."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
a,b,out=map(Path,sys.argv[1:4]);R=F(sys.argv[4])
def inputs(p):
 m=json.loads(p.with_suffix('.json').read_text())
 lines=p.with_suffix('.dat').read_text().splitlines()
 h=lines[0].split();start=int(h[5])+1;stop=start+int(h[6])
 pairs=[tuple(map(int,z.split()))for z in lines[start:stop]]
 return m,lines,h,start,stop,pairs
m,_,_,_,_,A=inputs(a);B,G,h,start,stop,P=inputs(b)
def key(X,e):
 i,j,k=e;return (X[i],X[j],k)
used={key(m['ext'],p)for p in A};full={key(B['ext'],p)for p in P}
must={x if x in full else (x[0],x[1],0) for x in used}
assert must<=full and all(x[2]==1 for x in used-full)
def q(w):
 c,d=0,1
 for z in w:c,d=d,c+d*int(z)
 return d
qv=[q(w)for w in B['ext']]
include=[]
for p in P:
 i,j,k=p
 if key(B['ext'],p)in must or F(max(qv[i],qv[j]),min(qv[i],qv[j]))<=R: include.append(p)
h[6]=str(len(include))
out.with_suffix('.dat').write_text('\n'.join([' '.join(h)]+G[1:start]+[' '.join(map(str,p))for p in include]+G[stop:])+'\n')
out.with_suffix('.json').write_text(json.dumps(B,indent=2)+'\n')
print(json.dumps(dict(shallow=len(A),original_deep=len(P),selected=len(include),ratio=str(R))))
