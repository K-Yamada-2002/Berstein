"""Verify alternate background hypotheses for the stable-band transfer reduction."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json,sys
sys.path.insert(0,'research/2026-12-21-transfer')
from check import levels, graph
source=json.loads(Path('research/2026-12-20-width/maxima.json').read_text())
qset=sorted(F(n,d) for d in range(1,221) for n in range((41*d+9)//10,(113*d)//25+1) if gcd(n,d)==1)
assert len(qset)==6184
frontier=F('4.311899782449943136')
out={}
for name in ['cp21','cp28','cp35']:
    bans=source[name]['bans']
    assert set(bans)=={w[::-1] for w in bans}
    assert 2*max(map(len,bans))<=52
    v=levels.maximum(bans)
    tup=graph(bans)
    assert tup['states']==v['core']
    upper=F(v['upper'])
    targets=[q for q in qset if upper<=q-F(1,10**5)]
    earlier=[q for q in targets if q<frontier]
    out[name]=dict(bans=len(bans),maximum_upper=v['upper'],graph=tup,
                   eligible=len(targets),first=str(targets[0]),eligible_left=len(earlier))
print(json.dumps(out,indent=2))
