"""Exploratory exact second-post-digit relaxation of the H2 guard.
Classify individual omissions and test their union; report only the
maximal union if exact H2 tie can be verified."""
from pathlib import Path
import json
src=Path('post-context-guard.py').read_text()
exec(src[:src.index('R=[run(set())]')])
omitted={tuple(x)for x in json.loads(Path('post-context-ties.json').read_text())['maximal_safe_mask']}
required=[]
for i,w in base:
    for d in '123':
        if (i,w,d) in omitted:continue
        j=i
        for c in w+d:
            j=A[j][int(c)-1];assert j>=0
        for e in '123':
            if A[j][int(e)-1]>=0:required.append((i,w,d+e))
assert len(required)==len(set(required))
options=required
full=run(set());assert full['H2']==0
elementary=[run({o})for o in options]
safe={o for o,r in zip(options,elementary)if r['H2']<=0}
union=run(safe)
print(json.dumps(dict(required_options=len(options),elementary=elementary,
    individually_safe=len(safe),union=union,scope='noncentral guard only; exact ties separately verified'),indent=2))
