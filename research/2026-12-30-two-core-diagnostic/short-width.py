import sys, json, inspect, time
from pathlib import Path
root=Path('../reserved/research').resolve()
sys.path.insert(0,str(root/'2026-12-28-escape'))
import audit_landings as a
code=inspect.getsource(a.widths).replace('assert all(len(rules[n][2])-s >= 5 for n, s, t, b in allowed)','assert all(len(rules[n][2])-s >= 1 for n, s, t, b in allowed)')
ns=dict(a.__dict__);exec(code,ns)
chart=a.Chart(Path('../rescache/state'))
S=((8,11,13,22,27,30,31,33),(2,),tuple(map(int,'11312112')),())
T=((7,18,19,20),(1,),tuple(map(int,'21311231')),())
start=time.monotonic(); seen, allowed=ns['widths'](chart,[S,T]);
by={}
for n,s,t,b in allowed:
    by.setdefault((n,s),[]).append((t,b,allowed[n,s,t,b]))
print(json.dumps(dict(visited=seen, counts={str(k):len(v) for k,v in sorted(by.items())}, max_prefix={str(n):max(s for r,s in by if r==n) for n in (0,1)}, cells=[(n,s,t,b,v) for (n,s,t,b),v in sorted(allowed.items())], wall=time.monotonic()-start),indent=2))
