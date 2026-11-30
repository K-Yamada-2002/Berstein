"""Counts forced 3s in the exclusion proof's exact endpoint collars."""
from contextlib import redirect_stdout
import io,json,runpy
with redirect_stdout(io.StringIO()):
 n=runpy.run_path('gap4080/verify-endpoints.py')
for name,interval in [('left',n['LEFT']),('right',n['RIGHT'])]:
 roots,counts=n['roots'](*interval)
 c=[1+u.count('3')+v.count('3')for u,v in roots]
 print(json.dumps(dict(side=name,interval=list(map(str,interval)),depth=23,roots=len(roots),lower_bound=min(c),levels=sorted(set(c)))))
