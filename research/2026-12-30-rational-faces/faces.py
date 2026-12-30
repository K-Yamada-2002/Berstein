"""Classify all opposed-endpoint incidences lost under simultaneous conjugation."""
from pathlib import Path
import sys
import json
from itertools import combinations
from fractions import Fraction as F

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-30-centers"))
from component import I, matrix, model, GRAPHS, WORD, greedy
from boxes import dot, norm

EXCEPTIONS = {(0, ""), (0, "1113"), (1, ""), (1, "33")}
FAR_LOW = {(0, "3"), (0, "113"), (0, "31113"), (1, "333")}


TABLE = {
    (0, ""): (F(-8,5), F(4,5)),
    (0, "1113"): (F(-7,5), F(4,5)),
    (1, ""): (F(-33,26), F(1,13)),
    (1, "33"): (F(-45,26), F(1,13)),
    (0, "3"): (F(-7,11), F(4,11)),
    (0, "113"): (F(-4,11), F(4,11)),
    (0, "31113"): (F(-1), F(1,2)),
    (1, "333"): (F(-1,2), F(1,33)),
    (1, "12"): (F(5,2), F(-1,15)),
}


def table():
    for (k, w), (p, r) in TABLE.items():
        # x=p+r*sqrt(D)/2. First verify the period, then (cH+d)x=aH+b.
        D = (26, 2805)[k]
        q, s = TABLE[k, ""]
        a, b, c, d = matrix(WORD[k])
        assert q == F(a-d, 2*c) and s > 0 and q*q-s*s*D/4 == F(-b, c)
        a, b, c, d = matrix(w)
        assert (c*q+d)*p+c*s*r*D/4 == a*q+b
        assert (c*q+d)*r+c*s*p == a*s


def upstream(g, j, period):
    """All states leading to j by zero or more copies of period."""
    seen = {j}
    while True:
        before = len(seen)
        for i in range(len(g)):
            k = i
            for a in period:
                k = g[k][int(a)-1]
                if k < 0:
                    break
            if k in seen:
                seen.add(i)
        if len(seen) == before:
            return seen


def suffixes(g, states, word=""):
    yield word, states
    if len(word) < 7:
        for d in (1, 2, 3):
            pre = {i for i in range(len(g)) if g[i][d-1] in states}
            if pre:
                yield from suffixes(g, pre, str(d)+word)


def extract(name):
    g, o = model(name)
    greedy(g, GRAPHS[name])
    counts, far, wrong, extras = [], {}, set(), set()
    for k, j in enumerate(GRAPHS[name]):
        p = WORD[k]
        a, b, c, d = matrix(p)
        assert a*d-b*c == 1 and c > 0 and (a+d)**2-4 == (10400, 2805)[k]
        r = I((a+d)**2-4).sqrt()
        h, l = (a-d+r)/(2*c), (a-d-r)/(2*c)
        assert 0 < h < 1 and l < -3
        final = upstream(g, j, p)
        short = long = 0
        for w, states in suffixes(g, final):
            if w.endswith(p):
                continue
            a, b, c, d = matrix(w)
            assert a*d-b*c == (-1)**len(w)
            x1 = (a*l+b)/(c*l+d)
            if len(w) == 7:
                assert 0 < x1 < 1 and c*l+d < 0
                long += 1
                continue
            key = (k, w)
            if o not in states:
                if not (-1 < x1 < 1 and c*l+d < 0):
                    extras.add(key)
                continue
            short += 1
            x = (a*h+b)/(c*h+d)
            high = len(w) % 2 == 0
            assert I(1)/4 < x < I(4)/5
            if key in EXCEPTIONS:
                assert high and 10*x1 < -33 and x-x1 > 4
                wrong.add(key)
            else:
                assert (x1 > x if high else x1 < x)
            if not -1 < x1 < 1:
                assert x1 < -1 or x1 > 1
                # For the slope estimate isolate the unique largest |negative D|.
                if high and key not in EXCEPTIONS and key != (1, "12"):
                    assert 3 > x1-x
                far[key] = x, x1
        counts.append([len(final), short, long])
    assert wrong == EXCEPTIONS
    assert len(far) == 20 and set(TABLE) <= set(far)
    assert {j for j in far if len(j[1]) % 2} == FAR_LOW
    assert extras == {(0, "13"), (1, "3")}
    return counts, far


def row(x, y):
    return x+y, I(1), -x*y


def dual(n):
    return n[0]/2, n[1], n[2]


def nearest(x, y, X, Y):
    m, n = row(x, y), row(X, Y)
    u, v = dual(m), dual(n)
    a, b, c = dot(m, u), dot(m, v), dot(n, v)
    det = a*c-b*b
    assert det > 0
    h, k = y-x, Y-X
    A, B = (h*c-k*b)/det, (k*a-h*b)/det
    z = tuple(A*r+B*s for r, s in zip(u, v))
    return norm(z), z


def line(x, y, X, Y):
    # (t,u)=(t0,u0)+v(c,d), for z sending x to y and X to Y.
    p, q = (x+X)/2, (y+Y)/2
    r, s = x-X, y-Y
    assert r > 0 and s > 0
    t = (s-r)/(s+r)
    u = q-p-(p+q)*t
    c = (r*q+s*p)/(s+r)
    d = p*q+r*s/4-(p+q)*c
    return t, u, c, d


def disjoint(lines):
    checks = 0
    for (t,u,c,d), (T,U,C,D) in combinations(lines, 2):
        a, b = T-t, U-u
        m, n = c-C, d-D
        # An intersection requires a=mv and b=nv simultaneously.
        det = a*n-b*m
        if not (det > 0 or det < 0):
            vr = (a*m+b*n)/(m*m+n*n) if m*m+n*n > 0 else None
            if vr is None:
                assert a > m/2 and a > -m/2 or a < m/2 and a < -m/2
            else:
                assert 2*norm((t+c*vr, u+d*vr, vr)) > 1
        checks += 1
    assert checks == 496


def decimal(h):
    return str(h.floor(32))


def classify(name):
    counts, far = extract(name)
    lines, params = [], []
    for i, (x, X) in sorted(far.items()):
        if len(i[1]) % 2:
            continue
        for j in sorted(FAR_LOW):
            y, Y = far[j]
            d, _ = nearest(x, y, X, Y)
            if i not in EXCEPTIONS:
                assert 2*d > 1
                continue
            assert 2*d < 1
            t, u, c, e = line(x, y, X, Y)
            for h in (1, -1):
                params.append((h*t, h*u, c, e))
            lines.append([decimal(d), i, j])
    assert len(lines) == 16
    disjoint(params)
    lines.sort(key=lambda a: int(a[0]))
    assert [r[1:3] for r in lines[:2]] == [
        [(1, "33"), (0, "31113")], [(0, ""), (0, "31113")]]
    assert int(lines[2][0]) > 3*10**31
    return counts, lines


if __name__ == "__main__":
    table()
    out = {}
    for name in GRAPHS:
        out[name], data = classify(name)
        assert out.setdefault("lines", data) == data
    print(json.dumps(out, indent=2))
