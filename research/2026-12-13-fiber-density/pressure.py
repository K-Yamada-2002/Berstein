"""Exact pressure bounds for the three sevenths and the free continuations."""
from fractions import Fraction as F
from functools import cache
from itertools import product
import json

J = F(5, 19), F(19, 24)
DIGITS = '123'
SCALE = 10**9
ONE = 10**18
SEVEN = ('1313', '3131', '21312')
FREE = ('131', '2132', '2312', '2313', '3132')


def legal(w, bans):
    return all(b not in w for b in bans)


@cache
def bounds(w):
    a, b = J
    for d in reversed(w):
        a, b = 1/(int(d)+b), 1/(int(d)+a)
    return a, b


@cache
def weight(history, d, power, upper):
    a, b = bounds(history[::-1])
    q = 1/(int(d)+(a if upper else b))
    # Round SCALE*q**power outward without evaluating a real power.
    p, n = power.numerator, power.denominator
    v = q**p
    target = SCALE**n*v.numerator
    lo, hi = 0, SCALE
    while hi-lo > 1:
        k = (lo+hi)//2
        if k**n*v.denominator <= target:
            lo = k
        else:
            hi = k
    assert lo**n*v.denominator <= target <= hi**n*v.denominator
    return hi if upper else lo


def build(root, children):
    vertices = [root]
    index = {root: 0}
    graph = []
    for u in vertices:
        row = []
        for v, cost in children(u):
            if v not in index:
                index[v] = len(vertices)
                vertices.append(v)
            row.append((index[v], cost))
        graph.append(row)
        assert len(vertices) < 10000
    return index, graph


def iterate(graph, at=None):
    # With at=None we test the entire operator on the constant function.
    # Otherwise we lower bound the weight of all loops at one vertex.
    x = [ONE]*len(graph) if at is None else [0]*len(graph)
    if at is not None:
        x[at] = ONE
    delta = SCALE-1 if at is None else 0
    for k in range(1, 6001):
        x = [(sum(c*x[j] for j, c in row)+delta)//SCALE for row in graph]
        if k % 10:
            continue
        if at is None and max(x) < ONE:
            return dict(vertices=len(graph), steps=k, upper=str(F(max(x), ONE)))
        if at is not None and x[at] > 8*ONE:
            return dict(vertices=len(graph), steps=k, lower=str(F(x[at], ONE)))
    raise AssertionError("No certificate within the iteration bound")


def hits(t):
    a, b, c, d = t
    z = [(c*x+d*u)*y-(a*x+b*u)*v
         for x, u in ((5, 19), (19, 24)) for y, v in ((5, 19), (19, 24))]
    return min(z) <= 0 <= max(z)


def step(t, digit, left):
    a, b, c, d = t
    i = int(digit)
    m = (b, a+i*b, d, c+i*d) if left else (c-i*a, d-i*b, a, b)
    if m[0] < 0 or (m[0] == 0 and m[1] < 0):
        m = tuple(-z for z in m)
    return m


def fiber(p, n, initial, bans, memory, loop=None, exponent=F(499, 1000)):
    upper = loop is None
    power = exponent if upper else F(1, 2)
    t = (n, 3*n-p, 0, -n)
    for left in (True, False):
        for d in initial:
            t = step(t, d, left)
    assert hits(t) and all(len(b) <= memory+1 for b in bans)

    def children(state):
        t, l, r = state
        a, b, c, d = t
        assert abs(a*d-b*c) == n*n
        left = abs(c+2*d) < 2*n
        h = l if left else r
        for i in DIGITS:
            if not legal(h+i, bans):
                continue
            u = step(t, i, left)
            if hits(u):
                tail = (h+i)[-memory:]
                v = (u, tail, r) if left else (u, l, tail)
                yield v, weight(h, i, power, upper)

    index, graph = build((t, initial, initial), children)
    return iterate(graph, None if upper else index[loop])


def free_system():
    memory = 4
    root = "2"*memory
    def children(s):
        for d in DIGITS:
            if legal(s+d, FREE):
                yield (s+d)[-memory:], weight(s, d, F(32, 25), False)
    index, graph = build(root, children)
    return iterate(graph, index[root])


def verify():
    assert all(J[0] <= bounds(d)[0] < bounds(d)[1] <= J[1] for d in DIGITS)
    assert bounds('3')[1] < bounds('2')[0] < bounds('2')[1] < bounds('1')[0]
    banned = ('1312', '2131', '1313', '3131')
    assert all(3+bounds('1')[0]+bounds(w)[0] > F(21, 5) > F(29, 7)
               for w in ('12', '13'))
    assert set(SEVEN) == {b[::-1] for b in SEVEN}
    arms = [''.join(w) for w in product(DIGITS, repeat=2)]
    guard = max(3+bounds(x)[1]+bounds(y)[1] for x, y in product(arms, repeat=2)
                if legal(x[::-1]+'3'+y, SEVEN))
    assert guard < F(31, 7)-F(1, 100)
    contexts = {b[:i] for b in SEVEN for i in range(len(b))}
    pads = {s: ('1' if s == '2131' else '') for s in contexts}
    for a, b in product(contexts, repeat=2):
        assert legal(a+pads[a]+'22222'+(b+pads[b])[::-1], SEVEN)
    assert 5*10000**1000 < 10017**1000
    # The classical ceiling permits a 4 only next to 3 or 4.
    assert 4+1/(2+F(5, 6))+F(1, 5) > F('4.52')
    assert 4+2/(3+F(5, 6)) > F('4.52')
    assert 4+2/(4+F(5, 6)) > F('4.4')
    assert set(FREE) == {b[::-1] for b in FREE}
    assert all('22' not in b for b in FREE)
    assert F('4.4') > F(30, 7) > F(29, 7)
    return {
        '21/5': fiber(21, 5, '', banned, 4, exponent=F(57, 125)),
        '21/5 unrestricted': fiber(21, 5, '', (), 3),
        '22/5 unrestricted': fiber(22, 5, '', (), 3),
        '29/7': fiber(29, 7, '', banned, 3),
        '30/7': fiber(30, 7, '', (), 2),
        '31/7': fiber(31, 7, '12', SEVEN, 4, ((7, 0, 1, 7), '1121', '1211')),
        'guard_31/7': str(guard), 'joins_31/7': len(contexts)**2,
        'free': free_system(),
    }


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps(verify(), indent=2))
