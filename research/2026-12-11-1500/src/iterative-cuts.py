"""Effect of rederiving uniformly valid necessary cuts after preceding cuts."""
import sys,json,time
import state_frontier as F
import context_words as V
from guard_frontier import B,cap,compact
from fractions import Fraction
from pathlib import Path
t=Fraction(sys.argv[1]); depth=int(sys.argv[2]); out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
old=list(B); S=time.monotonic()
for i in range(8):
    F.B=V.B=old
    j=F.cut(t,depth)
    p=out/f'{i}.search.json'
    p.write_text(json.dumps(j,indent=2)+'\n')
    z=V.run(str(p))
    z['base']=old
    (out/f'{i}.check.json').write_text(json.dumps(z,indent=2)+'\n')
    print(json.dumps(dict(round=i,new_cuts=len(z['validated']),elapsed=time.monotonic()-S,**z['cap'])),flush=True)
    if not z['validated'] or 'cap' not in z['cap'] or Fraction(z['cap']['cap'])<t:break
    if len(old)+len(z['validated'])>480 or z['cap']['states']>700:break
    old=compact(old+z['validated'])
