"""Reconcile independently executed stock intervals against the fixed mask."""
from hashlib import sha256
from pathlib import Path
import json,sys
C,A=map(Path,sys.argv[1:3]); rows=sys.argv[3:]
with C.open() as f:
 _,n,e,l,h,T,*_=f.readline().split()
n,l,h,T=map(int,(n,l,h,T)); s=(h-l+1)*T
m=A.read_bytes(); assert len(m)==n*n*s and set(m)=={0,1}
done=[]; end=0
for f in rows:
 p=Path(f);ln=p.read_text().splitlines();r=json.loads(ln[-1])
 assert r['passed'] and r['failed_cells']==0 and not any('uncovered adopted' in a for a in ln)
 i,j=r['geometry_range'];assert i==end and i<j<=n*n
 assert m[i*s:j*s].count(1)==r['adopted_rows']
 # Shards from the replacement launcher have an explicit exit receipt.
 if p.with_suffix('.exit').exists():assert p.with_suffix('.exit').read_text().strip()=='0'
 done.append(r); end=j
assert end==n*n
adopted=sum(r['adopted_rows'] for r in done)
assert adopted==m.count(1)==12251402
print(json.dumps(dict(passed=True,sizes=[n*n,adopted],input_sha256=sha256(C.read_bytes()).hexdigest(),
    mask_sha256=sha256(m).hexdigest(),shards=done,mode="independent C++ stock, frozen full mask",
    source_sha256="9ac28cc8cd6075a99176952159bc4b163e680208d51daa3cad1c2d666e54e3d4"),indent=2))
