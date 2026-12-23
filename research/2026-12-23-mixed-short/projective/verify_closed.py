"""Replay a claimed reachable subtable with no access to any other candidate box."""
import json,sys,time
from certify import Graph,Table,prove
G=Graph(sys.argv[1]);T=Table(sys.argv[2],G)
data=json.load(open(sys.argv[3]));keys=[tuple(k) for k in data['rows']]
if 'maxdepth' in data:
    assert 1<=data['maxdepth']<=8
    T.depth=data['maxdepth']
assert len(set(keys))==len(keys)==data['checked'] and tuple(data['root']) in keys
# Reconstruct a fixed mask from the explicit subset, not from other table entries.
for k in keys:assert T.data[T.idx(*k)]
T.data=bytearray(len(T.data))
for k in keys:T.data[T.idx(*k)]=1
start=time.monotonic()
for n,k in enumerate(keys,1):
    ok,tests,left=prove(G,T,k)
    if not ok:raise RuntimeError(f'uncovered fixed row {k}, tested {tests}, remaining {left}')
    if n%100==0:print('verified',n,'/',len(keys),'elapsed',round(time.monotonic()-start,3),flush=True)
print('complete exact closed set',len(keys),round(time.monotonic()-start,3))
