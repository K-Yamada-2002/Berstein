"""Check published finite guard and padding front ends, excluding dead contexts."""
from pathlib import Path
import json, subprocess, sys, tempfile
from fractions import Fraction
p=Path(sys.argv[1]); floor=sys.argv[2]; root="11132/122112"
j=json.loads(p.read_text()); bans=j['forbidden']; live=set(j['live_contexts'])
prefixes={w[:i] for w in bans for i in range(len(w)) if all(b not in w[:i] for b in bans)}
dead=prefixes-live
# Eliminate only prefixes that reach a banned word regardless of next digit.
assert all(all(any((w+d).endswith(b) for b in bans) for d in '123') for w in dead)
assert live <= prefixes
src=Path('research/2026-12-04-finite-guard')
code=(src/'finite-guard.py').read_text()
needle='for s in sorted(states)'
assert code.count(needle)==1
code=code.replace(needle,'for s in sorted(states) if s in '+repr(tuple(sorted(live))))
code=code.replace('for a in states for b in states','for a in pads for b in pads').replace('pairs=len(states)**2','pairs=len(pads)**2')
with tempfile.TemporaryDirectory() as ts:
    c=Path(ts)/'guard.py';c.write_text(code)
    args=[str(Fraction(floor)),'18',root,','.join(bans)]
    j=json.loads(subprocess.check_output([sys.executable,'-B',str(c),*args]))
    k=json.loads(subprocess.check_output(['node',str(src/'check-directed.mjs'),*args]))
    assert j['passed'] and k['passed'] and j['padding']['pairs']==len(live)**2
    assert len(j['near'])==len(k['near'])==36
    print(json.dumps({"floor":floor,"bans":bans,"dead":sorted(dead),"window_positions":len(j['near']),
      "fraction_cases":j['bulk']['cases']+sum(x['cases'] for x in j['near']),
      "directed_visits":k['bulk']['visits']+sum(x['visits'] for x in k['near']),
      "padding_pairs":j['padding']['pairs']}))
