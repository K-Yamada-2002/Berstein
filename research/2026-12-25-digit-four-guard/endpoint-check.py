"""Exact comparison of the verified algebraic guard with the bound entry."""
from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).resolve().parents[1]
x=json.loads((p/'2026-12-25-unranked-four-guard/check.json').read_text())
e=json.loads((p/'2026-12-25-revisable/independent-2026-12-25/four-recomputed.json').read_text())
assert x['exact']==['8311159988035657/1927537420105401','-339714260/1927537420105401']
assert e['entry'][0]['cell']==62405 and e['entry'][0]['run']==[22,199]
lo,hi=F(x['lower']),F(x['upper']);d=F('4.31180159050316831821970')
a,b=map(F,e['entry'][0]['guaranteed'])
assert a<lo<hi<d<F('4.312')<b
assert F('4.311801590503168318')<lo<hi<F('4.311801590503168319')
assert len(e['strategy']['passes'])==6 and e['strategy']['passes'][-1]['remaining']==0
print(json.dumps(dict(exact=x['exact'],strict_extension_enclosure=[str(d-hi),str(d-lo)],
                      entry=e['entry'][0],registry_lower='4.311801590503168319'),indent=2))
