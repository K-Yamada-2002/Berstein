from pathlib import Path
from fractions import Fraction as F
import hashlib,json,sys
P=Path(__file__).resolve().parent
rows=Path(sys.argv[1]) if len(sys.argv)>1 else P/'rows.round34'
expected='3a2dcb1528e362fafa0f4057c33f26e8331d7a9bbaa1a7d35e214bb5d0e0fb15'
sha=hashlib.sha256()
with rows.open('rb')as f:
 for b in iter(lambda:f.read(1<<20),b''):sha.update(b)
assert sha.hexdigest()==expected
roots=json.load(open(P/'roots.json'))['roots'];byrow={}
for root in roots:byrow.setdefault(root['row'],[]).append(root)
n=atoms=0;count=0
for r,l in enumerate(rows.open()):
 v=list(map(int,l.split()));assert len(v)%2==0 and (not v or 0<=v[0] and v[-1]<=208)
 assert all(a<b for a,b in zip(v,v[1:]));n+=1;atoms+=sum(b-a for a,b in zip(v[::2],v[1::2]))
 for root in byrow.get(r,[]):
  a,b=root['band_atoms'];assert any(x<=a<b<=y for x,y in zip(v[::2],v[1::2]));count+=1
assert n==2627968 and atoms==468046689 and count==len(roots)
lo=min(F(q['guaranteed'][0])for q in roots);hi=max(F(q['guaranteed'][1])for q in roots)
for a,b in zip(roots,roots[1:]):
 a0,a1=map(F,a['guaranteed']);b0,b1=map(F,b['guaranteed']);assert max(a0,b0)<=min(a1,b1)
den=10**18
def fmt(q):return f'{q//den}.{q%den:018}'
print(json.dumps(dict(rows=n,atoms=atoms,sha256=sha.hexdigest(),root_count=count,chain_exact=[str(lo),str(hi)],chain_inward_18dp=[fmt((lo*den).__ceil__()),fmt((hi*den).__floor__())],status='PASS')))
