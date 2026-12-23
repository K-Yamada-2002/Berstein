"""Exact fixed-mask point/box diagnostics with a bounded larger move menu."""
from certify import Graph,Table,prove
import sys,json,time
G=Graph(sys.argv[1]);T=Table(sys.argv[2],G)
key=tuple(map(int,sys.argv[3].split(':')))
assert T.data[T.idx(*key)]
start=time.monotonic()
for d in map(int,sys.argv[4:]):
    T.depth=d;w={};res=prove(G,T,key,witness=w)
    print(json.dumps({'key':key,'depth':d,'accepted':res[0],'donors':res[1],'uncovered_parts':res[2],
                      'witness':w,'elapsed':round(time.monotonic()-start,3)}),flush=True)
    if res[0]:break
