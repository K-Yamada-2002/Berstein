"""Exact tie and monotonicity certificate for second-post-digit guard."""
from pathlib import Path
import json
src=Path('source-context-ties.py').read_text()
exec(src[:src.index("D=json.loads")])
D=json.loads(Path('second-post-guard.json').read_text());assert D['required_options']==68 and D['individually_safe']==10
safe={tuple(r['omitted'][0])for r in D['elementary']if r['H2']==0}
assert len(safe)==10 and safe=={tuple(o)for o in D['union']['omitted']} and D['union']['H2']==0
for r in D['elementary']+[D['union']]:
    if r['H2']==1:continue
    assert r['H2']==0
    for e in r['best']:
        a,b=cf(e['left']);c,d=cf(e['right'])
        assert (3+a+c,b+d)==(F(16867,3834),F(-107,3834))
print(json.dumps(dict(required=68,safe_single=10,unsafe_single=58,unique_maximal_omissions=sorted(safe),
    safe_subsets=1024,scope='exact H2 guard; no central cover'),indent=2))
