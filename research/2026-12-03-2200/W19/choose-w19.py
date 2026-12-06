from pathlib import Path
from fractions import Fraction as F
import json,sys
p=sys.argv[1];D=json.loads(Path('graft-'+p+'.json').read_text())
M=Path('mask.bin').read_bytes();d=bytearray(len(M));good=[];seen=set();betaL=F('4.3736767880593455966');betaR=F('4.3736767880593455968');cap=F('4.373676583425')
for o in D['probes']:
 if not M[o['idx']] or o['chart'][0] in seen:continue
 lo,hi=map(F,o['candidate'])
 lo=max(cap,lo)
 if not lo<hi or p=='join' and not lo<betaL<betaR<hi:continue
 o['candidate']=[str(lo),str(hi)]
 o['chain']['guard_floor']=str(lo);o['chain']['upper']=str(hi);o['chain']['chain'][0][0:2]=[str(lo),str(hi)]
 d[o['idx']]=1;good.append(o);seen.add(o['chart'][0])
 if len(good)>=9:break
assert good
Path(p+'.demand.bin').write_bytes(d)
Path(p+'.selected.json').write_text(json.dumps(good,indent=2)+'\n')
for i,o in enumerate(good):Path(f'{p}-chain-{i:02}.json').write_text(json.dumps(o['chain'])+'\n')
print(p,len(good))
