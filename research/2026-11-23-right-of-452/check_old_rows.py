import json, sys
from fractions import Fraction as Q
from pathlib import Path

p = Path(sys.argv[1])
meta = json.loads((p / 'table.meta.json').read_text())
roots = json.loads((p / 'roots.json').read_text())['table']['rows']
bits = (p / 'table.alive.bin').read_bytes()
n, lo, hi, types = len(meta['keys']), meta['low'], meta['high'], len(meta['bands'])
def require(ok, detail):
    if not ok:
        raise ValueError(detail)
require(len(bits)==n*n*(hi-lo+1)*types and not (set(bits)-{0,1}), 'mask shape')
for a, b, g, k, low, high, start, stop, states in [
    ('121313','1311131',593,-32,1,29,2,28,None),
    ('12131','13122',550,-36,1,29,2,28,([3,1,[3,1]],[0,1,[2,2]])),
    ('121333','1312333',247,-131,6,13,7,12,([1,0,[3,3]],[1,1,[3,3]])),
]:
    row = next(r for r in roots if (r['a'],r['b'],r['center'],r['geometry'],r['bin'])==(a,b,3,g,k))
    if states is not None:
        require((meta['keys'][g//n],meta['keys'][g%n])==states, 'state mapping')
    expected = list(range(start,stop+1))
    require(row['types']==expected and list(map(Q,row['band']))==[Q(low,32),Q(high,32)], 'root record')
    offset = (g*(hi-lo+1)+k-lo)*types
    for t in expected:
        require(bits[offset+t]==1, 'not adopted')
        require(list(map(Q,meta['bands'][t]))==[Q(t-1,32),Q(t+1,32)], 'band convention')
print('Archived attached/detached donor row bindings verified')
