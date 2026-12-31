"""Rational caps slightly higher than H2 can admit extra freedoms while
still beating E11. Guard only; report unions and conservative greedy
relaxation when individual freedoms conflict."""
from pathlib import Path
from fractions import Fraction as F
import json
src=Path('second-post-guard.py').read_text()
exec(src[:src.index('full=run(set())')])
E=json.loads(Path('second-post-guard.json').read_text())['elementary']
caps=[F('4.311075'),F('4.3111'),F('4.31112'),F('4.3112'),F('4.3113')]
out=[]
for cap0 in caps:
    elig=[r for r in E if F(r['hi'])<=cap0]
    single_unsafe=[r for r in E if F(r['lo'])>cap0]
    assert len(elig)+len(single_unsafe)==len(E)
    elig.sort(key=lambda r:F(r['hi']))
    allowed={tuple(r['omitted'][0])for r in elig}
    union=run(allowed)
    if F(union['hi'])<=cap0:
        result=union;unique=True
    else:
        good=set()
        for r in elig:
            o=tuple(r['omitted'][0]);cand=run(good|{o})
            if F(cand['hi'])<=cap0:good.add(o)
        result=run(good);unique=False
    assert F(result['hi'])<=cap0
    out.append(dict(cap=str(cap0),individually_safe=len(elig),individually_unsafe=len(single_unsafe),
                    union=union,unique_maximal=unique,selected=result))
print(json.dumps(dict(results=out,scope='guard only; no forward central coverage'),indent=2))
