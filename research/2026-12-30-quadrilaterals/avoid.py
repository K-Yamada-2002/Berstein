#!/usr/bin/env python3
"""Exact height obstructions for a prescribed pair of sites."""

from fractions import Fraction as Q
from collections import Counter
from math import gcd, lcm


def check(d, a, b, t, cap=5000):
    # Lattice bases have columns (1,0),(a,1) and (0,d),(1/d,db).
    assert all(isinstance(v, Q) for v in (d, a, b, t))
    assert 0 < d < 1 and 0 < t < 5 and d*d*t < 4
    # All admissible coordinates are in (1/4, 5).
    unit = 1 << 56
    dn, dd = d.as_integer_ratio()
    an, ad = a.as_integer_ratio()
    bn, bd = b.as_integer_ratio()
    tn, td = t.as_integer_ratio()
    r = lcm(ad, dd*bd, dn)
    base = ((r, 0, r*an//ad, r),
            (0, r*dn//dd, r*dd//dn, r*dn*bn//(dd*bd)))

    def vectors(x, y):
        for i in range(2):
            yield i, 1, 0
        # Suggestions only. Any primitive vector is legal.
        for m in (x, -y):
            for j in range(2):
                if not j:
                    n, h = m*ad-unit*an, unit*ad
                else:
                    n = unit*dd*dd*bd-m*dn*dn*bn
                    h = m*dn*dn*bd
                    if h < 0:
                        n, h = -n, -h
                h0, h1, k0, k1 = 0, 1, 1, 0
                while h:
                    z, w = divmod(n, h)
                    h0, h1 = h1, h0+z*h1
                    k0, k1 = k1, k0+z*k1
                    if k1 > 400:
                        break
                    yield j, h1, k1
                    n, h = h, w

    counts = Counter()
    calls = deepest = denominator = 0
    scale = td*r*r*unit

    def cover(l, h, u, v, depth):
        nonlocal calls, deepest, denominator
        calls += 1
        if calls > cap or depth > 85 or h-l < 2 or v-u < 2:
            raise ValueError('resource limit')
        deepest = max(deepest, depth)
        x, y = (l+h)//2, (u+v)//2
        best, which = (x+y)*scale, None
        for i, p, q in vectors(x, y):
            e, f, g, k = base[i]
            A, B = unit*(e*p+g*q), f*p+k*q
            cost = tn*abs((A-B*x)*(A+B*y))
            if cost >= (x+y)*scale:
                continue
            if all(tn*abs((A-B*u0)*(A+B*v0)) < (u0+v0)*scale
                   for u0 in (l, h) for v0 in (u, v)):
                assert gcd(p, q) == 1
                counts[i, p, q] += 1
                denominator = max(denominator, q)
                return
            if cost < best:
                best = cost
                which = int(A*B < 0) if A*B else 2
        if which is None:
            raise ValueError(('no witness', l, h, u, v))
        if which == 2 or h-l > 4*(v-u) or v-u > 4*(h-l):
            which = int(h-l < v-u)
        if which:
            cover(l, h, u, y, depth+1)
            cover(l, h, y, v, depth+1)
        else:
            cover(l, x, u, v, depth+1)
            cover(x, h, u, v, depth+1)

    cover(unit//4, 5*unit, unit//4, 5*unit, 0)
    assert calls == 2*sum(counts.values())-1
    return calls, deepest, len(counts), denominator


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    for row in [('1/2', '49/200', '49/200', '4.5509'),
                ('51/100', '17/60', '17/60', '4.6561'),
                ('53/100', '41/120', '41/120', '4.6365'),
                ('7/10', '27/125', '27/125', '4.1917'),
                ('5/7', '9/40', '9/40', '4.179'),
                ('143/200', '223/1000', '223/1000', '4.1828')]:
        print(*row, *check(*map(Q, row)))
