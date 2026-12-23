"""Optional numerical polynomial fitting; exact checks are separate."""
from pathlib import Path
import json,os,sys,importlib.util
D=Path(__file__).resolve().parent
R=Path(os.environ.get("BERSTEIN_ROOT",D.parents[1]))
# Load repository fit functions, not their verifier.
sys.path.insert(0,str(R/'research/2026-12-20-levels'))
spec=importlib.util.spec_from_file_location('oldfit',R/'research/2026-12-20-levels/find.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
hulls=json.loads((D/'hull.json').read_text())
for name in ('mix1317','mix13cp35'):
    b=hulls[name]['safe']['bans']
    edges,_=mod.graph(b)
    y,v=mod.fit(edges)
    (D/(name+'.poly')).write_text(''.join(' '.join(map(str,row))+'\n' for row in v))
    print(name,len(edges),repr(y),flush=True)
