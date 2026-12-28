#!/usr/bin/env python3
from pathlib import Path
import sys, tempfile, json, copy
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/"research/2026-12-28-seventh"))
import seventh as s
def reject(label, f):
    try: f()
    except (AssertionError,ValueError,IndexError): return label
    raise RuntimeError("mutation unexpectedly accepted: "+label)
roots,_,edges=s.d.literal.graph(s.LITERALS)
results=[]
results.append(reject("missing seventh history",lambda:s.d.literal.equivalent(roots,edges,s.STRONG[:-1])))
results.append(reject("drop second activation source",lambda:s.d.literal.equivalent(roots,edges,s.d.RULES+(((8,), "2", s.d.C,""),))))
base=s.MASK.read_text()
with tempfile.TemporaryDirectory() as p:
    old=s.MASK;s.MASK=Path(p)/"via27.txt"
    # Any of these must fail before the cover is called.
    for label,mut in [
       ("wrong origin set",base.replace("18,19,20 3","18,19 3",1)),
       ("omitted cut", "\n".join(base.splitlines()[:-1])+"\n"),
       ("duplicate slot", base+base.splitlines()[1]+"\n"),
       ("reversed interval", "\n".join([base.splitlines()[0], " ".join(base.splitlines()[1].split()[:4]+["800","300"])]+base.splitlines()[2:])+"\n"),
    ]:
        s.MASK.write_text(mut)
        results.append(reject(label,s.histories))
    s.MASK=old
r=json.loads(s.RECEIPT.read_text())
bad=copy.deepcopy(r);bad["proof"]["strategy"]["unresolved"]=1
results.append(reject("nonzero pending",lambda:s.check(bad)))
print(json.dumps(dict(rejected=results),indent=2))
