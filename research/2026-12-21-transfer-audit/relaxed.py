"""Recover and verify the maximal reversal-closed deletion from this cp35 list."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"2026-12-21-transfer"))
from check import levels,graph
data=json.loads((here/'thin-second.json').read_text())
omit={v for w,s in data.items() if s['result']=='safe' for v in (w,w[::-1])}
b=[w for w in levels.words('cp35') if w not in omit]
assert len(b)==29 and len(omit)==12
assert all('3' in w for w in b) and set(b)=={w[::-1] for w in b}
assert max(map(len,b))*2<=52
row=levels.maximum(b)
g=graph(b)
assert g['states']==row['core']==91 and g["to_hub"]<=6
qs=sorted(F(n,d) for d in range(1,221) for n in range((41*d+9)//10,(113*d)//25+1) if gcd(n,d)==1)
assert len(qs)==6184 and qs[:2]==[F(41,10),F(898,219)]
assert F(row['upper'])<qs[1]-F(1,100000)
print(json.dumps(dict(omit=sorted(omit),bans=b,maximum=row,graph=g),indent=2))
