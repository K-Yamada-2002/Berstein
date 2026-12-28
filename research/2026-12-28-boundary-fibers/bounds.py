"""Finite enclosures for continued-fraction shapes and one-step costs."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / '2026-12-28-projective'))
from cover import Table

if not __debug__:
    raise RuntimeError("Assertions required")

S = 10**12
GRID = 1 << 56
T = Table()
assert (T.n, T.grid) == (10, 36)


def f(d, r):
    return 1 / (d+r)


def image(m, r):
    a,b,c,d = m
    assert c*r+d > 0
    return (a*r+b)/(c*r+d)


def encl(reverse):
    """For each state return intervals bounding the two extremes separately."""
    arcs = [[] for _ in range(T.n)]
    for i, edges in enumerate(T.edges):
        for d,j in enumerate(edges, 1):
            if j >= 0:
                if reverse:
                    arcs[j].append((d,i))
                else:
                    arcs[i].append((d,j))

    box = [((0, GRID), (0, GRID))] * T.n
    for _ in range(75):
        def step(row):
            def end(side, op):
                lo = op(GRID**2 // (d*GRID+box[j][side][1]) for d,j in row)
                hi = op(-(-GRID**2 // (d*GRID+box[j][side][0])) for d,j in row)
                assert lo <= hi
                return lo,hi
            return end(1,min),end(0,max)
        box = list(map(step,arcs))
    return [tuple((F(x,GRID), F(y,GRID)) for x,y in ranges) for ranges in box]


def geometry():
    past, tail = encl(True), encl(False)
    for i, row in enumerate(T.edges):
        m = T.charts[i]
        a,b,c,h = m
        for r in (past[i][0][0], past[i][1][1]):
            assert F(1,4) < r < F(4,5)
            assert a-b*r > 0
            k = abs((h*r-c)/(a-b*r))
            assert k < F(15,1000)
            assert k*T.unit < F(991,1000)*T.rho[i]
        for pair,side in zip(tail[i],(-1,1)):
            for x in pair:
                assert abs(image(m,x)-F(side,2)) < F(1,10**9)
        for d,j in enumerate(row, 1):
            if j >= 0:
                # Lower bound on the child span. Use inner endpoints.
                x,y = tail[j][0][1], tail[j][1][0]
                assert image(m,f(d,x))-image(m,f(d,y)) > F(41,1000)
    return [r[0][0] for r in past]


def ceil_cost(r, d, a, b):
    """Ceiling of S*(d+r)^(-a/b)."""
    t = (r+d)**a
    l,h = 0,S
    while l+1 < h:
        x = (l+h)//2
        if x**b * t.numerator >= S**b * t.denominator:
            h = x
        else:
            l = x
    assert F(l,S)**b*t < 1 <= F(h,S)**b*t
    return h


def one_step(a,b):
    lower = geometry()
    return [[ceil_cost(r,d,a,b) for d in (1,2,3)] for r in lower]


if __name__ == "__main__":
    print(one_step(1,5))
