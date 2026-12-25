"""Folded periods at and above the elementary rational separation scale."""
from collections import deque
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, gcd
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
jump = runpy.run_path(str(HERE.parent/'jump/check.py'))
cf, mul, det = [jump[k] for k in ('cf', 'mul', 'det')]
from escape import seams  # path set by jump

HINGE = 94
INITIAL = '12', '21'
ODD = '12221', '22112'
EVEN = ('1222112221', '2211222112'), ('122112212221', '221221122112')
CONNECT = ('11', '12', '21', '22', '1122')
B = (0, 10, 10, -11)


def transpose(m):
    a, b, c, d = m
    return a, c, b, d


def triple(x, y, z):
    (a, b, c), (d, e, f), (g, h, i) = [(a-d, b, c) for a, b, c, d in map(cf, (x, y, z))]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def discriminant(x, y):
    a, b, c, d = cf(x)
    assert det(cf(x)) == det(cf(y)) == 1
    assert sum(cf(y)[::3]) == a+d
    return (a+d)**2-4


def follow(g, i, x, y):
    while x or y:
        left, = {b for j, d, b in g[i]}
        if left:
            k, x = x[0], x[1:]
        else:
            k, y = y[0], y[1:]
        i, = [j for j, d, b in g[i] if k == d]
    return i


def distances(g):
    pred = {u: [] for u in g}
    for i in g:
        for j, d, b in g[i]:
            pred[j].append(i)
    dist = {HINGE: 0}
    todo = deque(dist)
    while todo:
        i = todo.popleft()
        for j in pred[i]:
            if j not in dist:
                dist[j] = dist[i]+1
                todo.append(j)
    assert len(dist) == len(g) == 875 and max(dist.values()) == 52
    return max(dist.values())


def witness(n):
    x, y = [u+n*v for u, v in zip(INITIAL, ODD)]
    w = x+y[2:][::-1]+'1112'
    a, b, c, d = cf(w)
    t = 6+F(a-d, c)
    assert 10*c*(t-F(41, 10)) == (-1)**(n+1)
    assert det(cf(w)) == 1 and gcd(a-d, c) == 1 and gcd(a+d, c) in [1, 401]
    assert F(4) < t < F(42, 10)
    return dict(period=w, t=str(t), c=c, sign=(-1)**(n+1))


def check():
    assert mul(cf('1112'), (10, 19, 0, -10)) == mul(transpose(cf('21')), B)
    # 1-F_111 = F_21
    assert mul((-1, 1, 0, 1), cf('111')) == cf('21')
    cross = mul(mul(transpose(cf('21')), B), cf('12'))
    assert cross == (8, 4, 7, -9)
    f, rules, chart, g, _ = jump['chart_data']()
    st, _, _ = jump['transitions'](f, rules, chart)
    stats, entries = seams(f, chart)
    assert stats['risky'] == 0
    assert tuple(st[HINGE][-1]) == (7, -9, -8, -4)
    x, y = [u+3*v for u, v in zip(INITIAL, ODD)]
    i, s, t = (222, x[:14], y[:14])
    assert (i, s, t) in set(entries)
    assert follow(g, i, x[14:], y[14:]) == HINGE
    for u, v in (ODD, *EVEN):
        assert set(u+v) == set('12') and follow(g, HINGE, u, v) == HINGE
        p = mul(mul(transpose(cf(v)), cross), cf(u))
        assert p == tuple((-1)**len(u)*k for k in cross)
    a, b = [discriminant(u, v) for u, v in EVEN]
    assert all(n > 0 and isqrt(n)**2 < n for n in (a, b, a*b))
    assert all(det(cf(w)) == 1 and sum(cf(w)[::3]) > 2 for w in CONNECT)
    minors = [triple(*ws) for ws in combinations(CONNECT, 3)]
    assert all(minors)
    return dict(hinge=HINGE, max_steps=distances(g), entrance=[x, y], cross=cross,
                discriminants=[a, b], connectors=CONNECT, minors=minors,
                examples=[witness(n) for n in range(6)])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(), indent=2))
