"""Exact matched return certificates for small rational heights. No search."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
import gzip
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIGITS = "123"
J = F(5, 19), F(19, 24)
RULES = {"F": ("131", "2132", "2312", "2313", "3132"), "S": ("131",)}
LIMITS = {"F": F("4.099"), "S": F("4.234")}


def legal(w, bans):
    return all(b not in w for b in bans)


def interval(w):
    lo, hi = J
    for d in reversed(w):
        lo, hi = 1/(int(d)+hi), 1/(int(d)+lo)
    return lo, hi


def guards(kind):
    bans = RULES[kind]
    assert set(bans) == {b[::-1] for b in bans}
    h = LIMITS[kind]
    assert 2+2*J[1] < h
    radius = 2 if kind == "F" else 1
    # Every center of digit 3 at distance > radius is interior to an arm.
    arms = ["".join(w) for w in product(DIGITS, repeat=radius)]
    bulk = max(3+interval(l)[1]+interval(r)[1] for l, r in product(arms, repeat=2)
               if legal(l[::-1]+"3"+r, bans))
    assert bulk < h
    near = []
    if kind == "F":
        # A 3 at distance two sees the mark on its inward side.
        for word in map("".join, product(DIGITS, repeat=4)):
            if not legal(word, bans) or not word.startswith(("133", "23")):
                continue
            near.append(3+interval(word[0]+"3")[1]+interval(word[2:])[1])
        assert max(near) < h
    suffixes = {b[:i] for b in bans for i in range(len(b))}
    pads = {}
    for s in sorted(suffixes):
        # A cut can be finished by a short pad and then a run of 2s.
        pads[s] = next(w for w in ("", "1", "2", "3", "11", "33")
                       if legal(s+w+"2222", bans))
    for x, y in product(pads, repeat=2):
        assert legal(x+pads[x]+"2222"+(y+pads[y])[::-1], bans)
    return dict(bulk=str(bulk), near=str(max(near)) if near else None,
                ceiling=str(h), pads=pads, joins=len(pads)**2)


def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for k in map(int, w):
        a, b, c, d = b, a+k*b, d, c+k*d
    return a, b, c, d


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def adj(x):
    a, b, c, d = x
    return d, -b, -c, a


def det(x):
    a, b, c, d = x
    return a*d-b*c


def check(row, margins=None):
    value, kind, u, v, l, r, x, y = row.split()
    q = F(value)
    language = {"X":"S","Y":"F"}.get(kind,kind)
    assert q-LIMITS[language] >= F(1, 1000)
    bans = RULES[language]
    suffixes = {b[:i] for b in bans for i in range(len(b))}

    def ctx(w):
        return max((s for s in suffixes if w.endswith(s)), key=len)

    for start, a, b in ((u, l, x), (v, r, y)):
        assert start and a and b and set(start+a+b) <= set(DIGITS)
        assert start[0] != "3"
        if kind == "F":
            assert start.startswith(("11", "12", "133", "21", "22", "23"))
        base = ctx(start) if kind == "Y" else start[-2:] if kind == "X" else start
        assert legal(base+a, bans) and legal(base+b, bans)
        assert ctx(start) == ctx(start+a) == ctx(start+b)
    if kind in ("X", "Y"):
        # Only an occurrence of 131 entirely inside a stem can escape
        # the ordinary S bound. Check all these positions with free tails.
        w = u[::-1]+"3"+v
        for i in (range(len(w)) if kind == "Y" else range(1, len(w)-1)):
            if i != len(u) and (kind == "X" and w[i-1:i+2] == "131" or kind == "Y" and w[i] == "3"):
                upper = 3+interval(w[:i][::-1])[1]+interval(w[i+1:])[1]
                assert upper <= q-F(1, 1000), (q, i, upper)
                if margins is not None:
                    margins.append(q-upper)
    assert l[0] != x[0]

    # T = V^{-1} D U up to an overall sign, D(t) = q-3-t.
    s = q-3
    reflection = (-s.denominator, s.numerator, 0, s.denominator)
    t = mul(adj(matrix(v)), mul(reflection, matrix(u)))
    assert abs(det(t)) == s.denominator**2
    for a, b in ((l, r), (x, y)):
        p, z = mul(t, matrix(a)), mul(matrix(b), t)
        assert p == z or p == tuple(-i for i in z)

    # Squaring gives strictly positive determinant-one return matrices.
    A, B = matrix(l+l), matrix(x+x)
    assert min(A+B) > 0 and det(A) == det(B) == 1
    assert det(tuple(a-b for a, b in zip(mul(A, B), mul(B, A)))) != 0
    # Unsquared maps for the dimension estimate.
    a, b = matrix(l), matrix(x)
    cost = (a[2]+a[3])*(b[2]+b[3])
    assert cost < 2**50
    lo, hi = interval(u+l*6)
    assert hi-lo < F(1, 1000)
    return q, kind, cost


def verify():
    assert all(J[0] <= interval(d)[0] < interval(d)[1] <= J[1] for d in DIGITS)
    assert interval("3")[1] < interval("2")[0] < interval("2")[1] < interval("1")[0]
    proof = {k: guards(k) for k in RULES}
    margins = []
    rows = [check(row, margins) for row in gzip.decompress((HERE/"pairs.txt.gz").read_bytes()).decode().splitlines()]
    assert min(margins, default=F(1)) >= F(1, 1000)
    expected = {F(i, j) for j in range(1, 221) for i in range(4*j, 5*j)
                if 10*i >= 41*j and 25*i <= 113*j}
    assert {q for q, _, _ in rows} == expected
    assert len(rows) == len(expected)
    assert all(F(i, 100) in expected for i in range(410, 453))
    cost, worst = max((c, q) for q, k, c in rows)
    return dict(checked=len(rows), languages=Counter(k for _, k, _ in rows),
                exceptional_positions=len(margins), minimum_margin=str(min(margins)),
                guards=proof, max_denominator_product=cost, largest_at=str(worst))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps(verify(), indent=2))
