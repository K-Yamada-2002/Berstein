"""Add only previously audited side labels, test lengths not in the old paired menu."""
from itertools import product
from pathlib import Path
import json,sys
source,out=map(Path,sys.argv[1:3]); meta=json.loads(Path(str(source)+'.json').read_text())
lines=Path(str(source)+'.dat').read_text().splitlines()
h=lines[0].split();T,P=int(h[5]),int(h[6]);pos=1+T+P
old={tuple(map(int,x.split()))for x in lines[1+T:pos]}
def Q(w):
 a,b=0,1
 for d in w:a,b=b,a+int(d)*b
 return b
ext=meta['ext'];q=list(map(Q,ext));candidates=[]
for i,j in product(range(len(ext)),repeat=2):
 l,r=len(ext[i]),len(ext[j]);a,b=sorted((q[i],q[j]))
 if min(l,r)<1 or max(l,r)<5 or l+r>9 or b>3*a or (i,j,0) in old:continue
 candidates.append((i,j,0))
assert {(j,i,k)for i,j,k in candidates}==set(candidates)
h[6]=str(P+len(candidates))
Path(str(out)+'.dat').write_text('\n'.join([' '.join(h),*lines[1:pos],*[' '.join(map(str,x))for x in candidates],*lines[pos:]])+'\n')
print(json.dumps(dict(original_pairs=P,added_pairs=len(candidates),unchanged_geometry=True)))
