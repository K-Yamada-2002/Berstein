"""Find an exact chain and report all unresolved gaps (a chart diagnostic)."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
l,u=map(F,sys.argv[1:3]); out=Path(sys.argv[3]); raw=[]
for p in sys.argv[4:]:
    raw.extend(json.loads(Path(p).read_text()))
pairs=sorted((F(a),F(b),[a,b,*v]) for a,b,*v in raw if F(a)<F(b))
a=l; gaps=[]; chain=[]; j=0
while a<u:
    top=a; best=None
    while j<len(pairs) and pairs[j][0]<=a:
        b,c,row=pairs[j];j+=1
        if c>top:
            top=c;best=row
    if best is not None:
        chain.append(best);a=top
    else:
        g=min(u,pairs[j][0]) if j<len(pairs) else u
        assert a<g
        gaps.append((a,g));a=g
if not gaps:
    out.write_text(json.dumps({"chain":list(reversed(chain)),"upper":str(u),"guard_floor":str(l)},indent=2)+"\n")
else:
    out.with_suffix(".gaps.json").write_text(json.dumps(
        [[str(a),str(b),float(a),float(b)] for a,b in gaps],indent=2)+"\n")
print(json.dumps({"chain_rows":len(chain),"gaps":[[float(a),float(b)]for a,b in gaps]}))
if gaps:sys.exit(1)
