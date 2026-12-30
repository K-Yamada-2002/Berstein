"""Replay the 90,000 data lines and check a convex cone at its eight corners."""
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("the replay needs assertions")
src = Path(__file__).resolve().parents[1] / '2026-12-28-projective'
D = json.loads((src / 'ordinary.json').read_bytes())
bands = []
for raw in (src / 'ordinary.txt').read_text().splitlines():
    fields = list(map(int, raw.split('|')[0].split()))
    assert len(fields) % 2 == 0
    bands.append(list(zip(fields[0::2], fields[1::2])))
assert len(bands) == 2400 and D['grid'] == 36 and D['labels'][3] == '2'
unit = D['unit']
assert unit == 2**32
cuts = [F(v, unit) for v in D['cuts']]
radii = [F(v, unit) for v in D['radii']]


def equation(a, b, c, d, i, j):
    """Evaluate M(C_i^{-1} X) = C_j^{-1}(-Y) after clearing denominators."""
    e, f, g, h = D['charts'][i]
    u, v, w, z = D['charts'][j]

    def det(x, y):
        r, s = h*x-f, e-g*x
        return (a*r+b*s)*(u+w*y) + (c*r+d*s)*(z*y+v)

    k = det(0, 0)
    p, q = det(1, 0)-k, det(0, 1)-k
    return p, q, det(1, 1)-k-p-q, -k


def in_band(p, q, g, z, i, j):
    if p <= 0 or q <= 0:
        return False
    t = p + q
    if abs(g) > radii[j]*p+radii[i]*q:
        return False
    for k in reversed(range(12)):
        if cuts[k]*t <= q <= cuts[k+1]*t:
            for l, r in bands[240*i+24*j+12+k]:
                def height(m):
                    x = F(m, 36)-F(1, 2)
                    return (t+g*x)*x
                if height(l) <= z <= height(r):
                    return True
    return False


def cone():
    for k in [10, 11]:
        assert any(l <= 9 and r >= 27 for l, r in bands[804+k])
    assert cuts[-1] == F(1, 2)
    for e, b, c in product([0, 30], [-30, 30], [0, 2]):
        p, q, g, z = equation(500-e, b, c, 500+e, 3, 3)
        t = p+q
        assert t > 0 and min(p, q) >= cuts[10]*t
        assert abs(g) <= radii[3]*t
        assert abs(z)+F(abs(g), 16) <= F(t, 4)


def finite(path):
    data = path.read_bytes()
    rows = data.splitlines()
    assert len(rows) == 90000
    states = set()
    for n, row in enumerate(rows, 1):
        h, a, d, i, j = map(int, row.split())
        assert h == n and 0 <= i < 10 and 0 <= j < 10
        p, q, g, z = equation(a, a*d-n, 1, d, i, j)
        assert in_band(p, q, g, z, i, j) or in_band(q, p, -g, -z, j, i), n
        if (i, j) != (3, 3):
            states.add(n)
    print(json.dumps(dict(corners=8, finite=len(rows), other=len(states),
                          last_other=max(states, default=0),
                          sha256=hashlib.sha256(data).hexdigest()), indent=2))


if __name__ == '__main__':
    cone()
    finite(Path(sys.argv[1]))
