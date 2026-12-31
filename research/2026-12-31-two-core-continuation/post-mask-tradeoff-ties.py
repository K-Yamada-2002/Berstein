"""Exact maximal-mask classification for the original 36 elementary
source/post-digit omissions; no central cover is asserted."""
from pathlib import Path
import json
src=Path('source-context-ties.py').read_text()
exec(src[:src.index("D=json.loads")])
D=json.loads(Path('post-mask-tradeoff.json').read_text())
base=json.loads(Path('post-context-ties.json').read_text())['maximal_safe_mask']
out=[]
for fam in D['families']:
    opt=fam['optional_sources'];expected={tuple(o)for o in base}|{(i,'211312112',d)for i in opt for d in '123'}
    actual={tuple(o)for o in fam['union']['omitted']}
    assert actual==expected and fam['single_safe']==len(expected)and fam['unsafe']==24
    assert fam['union']['H2']==0
    n=0
    for r in fam['elementary']+[fam['union']]:
        if r['H2']==0:
            for e in r['best']:
                a,b=cf(e['left']);c,d=cf(e['right'])
                assert (3+a+c,b+d)==(F(16867,3834),F(-107,3834))
            n+=1
        else:assert r['H2']==1 and len(r['omitted'])==1 and tuple(r['omitted'][0])not in expected
    out.append(dict(optional=opt,elementary_omissions=len(fam['elementary']),safe_count=len(expected),
                    safe_subsets=2**len(expected),strictly_unsafe_single=24,exact_ties=n))
assert out[-1]['safe_subsets']==4096
print(json.dumps(dict(families=out,scope='guard-only maximal relaxation; exact safety follows by monotonicity'),indent=2))
