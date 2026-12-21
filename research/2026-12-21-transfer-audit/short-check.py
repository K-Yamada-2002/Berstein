"""Independent transfer-operator signs and graph hypotheses for two short alternatives."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'2026-12-20-levels'))
from levels import graph,verify
cells=json.loads((here/'dim-short.json').read_text())
for label, x in sorted(cells.items()):
    b=x['bans']
    assert 'short'+str(len(b))==label
    assert all('3' in w for w in b)
    assert set(b)=={w[::-1] for w in b}
    assert max(map(len,b)) <= (8 if label=="short13" else 10)
    e,h=graph(b)
    assert h==x['hub'] and e[h][1]==h
    reachable={h}
    for _ in range(6):
        reachable|={i for i,row in enumerate(e) if any(t in reachable for t in row)}
    assert len(reachable)==len(e)
    vec=[list(map(int,r.split())) for r in (here/(label+'.poly')).read_text().splitlines()]
    for name,lower in [('lower',True),('upper',False)]:
        receipt=x[name]
        assert verify(e,vec,F(receipt['bound']),lower)==receipt
    print(label,len(e),x['lower']['bound'],x['upper']['bound'])
