from fractions import Fraction as Q
from pathlib import Path
import json,sys
raw,polynomial,guard=[list(map(json.loads,Path(x).read_text().splitlines()))for x in sys.argv[1:]]
assert len(raw)==len(polynomial)==len(guard)==674
assert all(r['status']=='exact-positive' and a['exact'] and g.get('separator') and not g['violations'] and not g['inconclusive'] and r['height']==a['height']==g['height'] for r,a,g in zip(raw,polynomial,guard))
T={Q(r['height'])for r in raw}
assert len(T)==674
E={Q(a,q)for q in range(1,65)for a in range(4*q,5*q+1) if Q('4.1')<=Q(a,q)<=Q('4.3736')}
assert E<=T and len(E)==348 and min(T)==Q('4.1') and max(T)<=Q('4.3736')
Z=sorted(T|{Q('4.3736')})
gap=max((b-a,a,b)for a,b in zip(Z,Z[1:]))
assert gap==(Q(1,1539),Q(235,57),Q(334,81))
print(json.dumps(dict(witnesses=len(T),all_small_denominators=len(E),max_mesh_spacing=str(gap[0]),at=[str(x)for x in gap[1:]],claim='mesh not interval')))
