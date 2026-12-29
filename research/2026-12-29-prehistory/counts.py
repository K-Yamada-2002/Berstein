"""Rooted language and growth estimates for the word-count bounds."""
from fractions import Fraction as F
from math import isqrt
import json
from envelope import A, B, P, Chart, base


def log_bounds(x):
    # Evaluate log(x) by reduction to [1,2] and a positive series.
    def log_small(y):
        assert 1 <= y <= 2
        z = (y-1)/(y+1)
        s = sum(2*z**j/j for j in range(1, 80, 2))
        return s, s+2*z**81/(81*(1-z*z))
    k = 0
    while x > 2:
        x /= 2
        k += 1
    return tuple(a+k*b for a, b in zip(log_small(x), log_small(F(2))))


def growth(graph):
    states = {i for i, _, _ in graph.edges}

    def reach(back):
        s = {32}
        edges = [(j, i) if back else (i, j) for i, d, j in graph.edges]
        while True:
            t = s | {j for i, j in edges if i in s}
            if s == t:
                return s
            s = t

    assert reach(True) == reach(False) == states
    assert graph.step[1, "1"] == 1
    binary = [1, 32]
    for i in binary:
        for d in "12":
            j = graph.step[i, d]
            if j not in binary:
                binary.append(j)

    def read(v, w):
        for d in w:
            v = graph.step[v, d]
        return v

    assert read(32, P[::-1]) == 32
    assert read(32, A[::-1]+"3"+B) == 30 and read(30, P) == 30
    v = {i:1 for i in states}
    for _ in range(120):
        w = {i:sum(v[j] for _, j in graph.g[i]) for i in states}
        v, old = w, v
    ratios = [F(v[i], old[i]) for i in states]
    lo, hi = min(ratios), max(ratios)
    assert lo > 2 and hi-lo < F(1, 10**21)
    u = 10**26
    root = isqrt(10*u*u)
    a = 4*log_bounds(lo)[0]/log_bounds(19+6*F(root+1, u))[1]
    b = 4*log_bounds(hi)[1]/log_bounds(19+6*F(root, u))[0]
    assert b-a < F(1, 10**20)

    def interval(a, b):
        return [base.G.q.decimal_bound(a, 20), base.G.q.decimal_bound(b, 20, True)]

    return dict(states=len(states), edges=len(graph.edges), binary=len(binary),
                spectral_radius=interval(lo, hi), exponent=interval(a, b))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(growth(Chart()), indent=2))
