"""Recheck all replacement rows against pinned original below-frontier certificates."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import sys,json
base=Path(sys.argv[1] if len(sys.argv)>1 else '../public-below').resolve()
sys.path.insert(0,str(base))
from verify import cf,check_row,image
raw=b''.join(p.read_bytes() for p in sorted(base.glob('pairs-[0-9][0-9].txt')))
assert sha256(raw).hexdigest()=='ce8577694cce2b34fda5adc99955d8b6b37e87cb819ff5ac5d4ff9026b7793dd'
rows=raw.decode().splitlines(); original={Q(l.split()[0]):l for l in rows};assert len(rows)==len(original)==2685
def cost(l):
 q,k,u,v,a,b,c,d=l.split();A,C=cf(a),cf(c);return (A[2]+A[3])*(C[2]+C[3])
def disjoint(l):
 q,k,u,v,a,b,c,d=l.split();assert a[0]!=c[0];I,J=image(a),image(c);assert I[1]<J[0] or J[1]<I[0]
expected={q for q,l in original.items() if cost(l)>=2**50}
overlay={};audit=[]
for l in Path('overlay.txt').read_text().splitlines():
 q=Q(l.split()[0]);assert q in expected and q not in overlay
 x=check_row(l);assert x[0]==q;disjoint(l);assert cost(l)<2**50
 overlay[q]=l;audit.append(x)
assert len(overlay)==41 and set(overlay)==expected
merged=[overlay.get(Q(l.split()[0]),l) for l in rows]
for l in merged:disjoint(l)
worst=max((cost(l),Q(l.split()[0])) for l in merged);assert worst[0]<2**50
print(json.dumps(dict(base_count=len(rows),replaced=len(overlay),verified_stem_centers=sum(x[3] for x in audit),minimum_stem_margin=str(min(x[2] for x in audit)),minimum_nonlinearity=min(x[4] for x in audit),max_cost=worst[0],max_cost_q=str(worst[1]),strict_fiber_dimension_lower='1/50',overlayed_plaintext_sha=sha256(('\n'.join(merged)+'\n').encode()).hexdigest()),indent=2))
