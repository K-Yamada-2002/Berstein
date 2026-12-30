"""Map the old certified mask to the generator's state ordering, without adding rows."""
import json,sys
from pathlib import Path
old,m,raw,out=sys.argv[1:]
a=json.load(open(old));b=json.load(open(m))
A=[(''.join(map(str,x)),p,''.join(map(str,z))) for x,p,z in a['keys']]
B=list(map(tuple,b['geometry']));N=len(A)
assert len(B)==N and set(B)==set(A)
K=(2*b['width']+1)*b['grid']
assert a['high']-a['low']+1==2*b['width']+1 and len(a['bands'])==b['grid']
raw=Path(raw).read_bytes()
assert len(raw)==N*N*K and set(raw)=={0,1} and sum(raw)==2131652
I=[A.index(x) for x in B]
F=b''.join(raw[(i*N+j)*K:(i*N+j+1)*K] for i in I for j in I)
assert sum(raw)==sum(F)
Path(out).write_bytes(F)
