"""Exact small checks on the scheduling rule in simultaneous.md."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd


def mul(m, n):
    a, b, c, d = m
    e, f, g, j = n
    return a*e+b*g, a*f+b*j, c*e+d*g, c*f+d*j


def adj(m):
    a, b, c, d = m
    return d, -b, -c, a


def value(m, p):
    a, b, c, d = m
    x, y = p
    return c*x*y-a*x+d*y-b


@lru_cache(None)
def corners(m):
    pts = [(0, 0), (0, 1), (1, 1), (1, 0)]
    zeros = [p for p in pts if value(m, p) == 0]
    for p, q in zip(pts, pts[1:]+pts[:1]):
        u, v = value(m, p), value(m, q)
        if u*v < 0:
            zeros.append(tuple(F(v*x-u*y, v-u) for x, y in zip(p, q)))
    return zeros


def check(n, A, depth):
    I = (1, 0, 0, 1)
    B = 16*(A+1)*n
    stats = Counter()
    vertices = set()

    def visit(root, m, u, v, i):
        if not corners(m):
            return
        a, b, c, d = m
        assert abs(a*d-b*c) == n and gcd(*m) == 1
        assert m == mul(adj(v), mul(root, u))
        vertices.add(m)
        stats["nodes"] += 1
        if max(map(abs, m)) > B:
            stats["early"] += 1
        for x, y in corners(m):
            assert value(m, (x, y)) == 0
            D = abs(c*x+d)
            assert D*abs(c*y-a) == n
            assert D*(v[2]*y+v[3]) == u[2]*x+u[3]
            p, r = F(u[2], u[3]), F(v[2], v[3])
            assert c == (c*x+d)*p/(1+p*x)+(c*y-a)*r/(1+r*y)
            stats["boundary"] += 1
        if i == depth:
            stats["leaves"] += 1
            return
        x, _ = corners(m)[0]
        left = (c*x+d)**2 < n
        assert (2*u[3])**2 >= n*v[3]**2 or left
        assert u[3]**2 <= 4*n*v[3]**2 or not left
        for k in range(1, A+1):
            digit = (0, 1, 1, k)
            if left:
                visit(root, mul(m, digit), mul(u, digit), v, i+1)
            else:
                visit(root, mul(adj(digit), m), u, mul(v, digit), i+1)

    for j in range(n):
        root = (n, -j, 0, 1)
        visit(root, root, I, I, 0)
    return n, len(vertices), stats["nodes"], stats["boundary"], stats["leaves"], stats["early"]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    for N in (1, 2, 3, 5, 7, 10, 25, 64, 100):
        print(*check(N, 3, 8))
