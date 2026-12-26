from pathlib import Path
from fractions import Fraction as F
import json,sys
for n in sys.argv[1:]:
 p=Path(n);j=json.load(open(p/'roots.json'));b=json.load(open(j['source']))['bans']
 (p/'bans.txt').write_text('\n'.join(b)+'\n')
 R=j['roots']+(json.load(open(p/'extra-roots.json'))if (p/'extra-roots.json').exists() else [])
 out=[];q=10**16
 for i,r in enumerate(R):
  a,b=map(F,r['guaranteed']);l=-((-a*q)//1);h=(b*q)//1
  assert l<h
  out.append(f'{i} {r["pair"][0]} {r["pair"][1]} {l//q}.{l%q:016} {h//q}.{h%q:016}')
 (p/'outer-input').write_text('\n'.join(out)+'\n')
