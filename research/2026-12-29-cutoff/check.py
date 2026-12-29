"""Finite comparisons between the rational-hole and binary-form tests."""

from fractions import Fraction as F
from math import gcd, isqrt
import json

S = 10**51
D = 97
ORDERS = (1, 2, 3, 5, 8, 13, 21, 34)


def bounds(q, t):
    # t is in units of 1/D. Outward rounding with denominator 2*D*q*S.
    def root(z):
        v = isqrt(S*S*z)
        return v, v + (v*v != S*S*z)
    r = q*t
    a, b = root(r*r - 4*D*D)
    c, d = root(r*r + 4*D*D)
    den = 2*D*q*S
    return ((F(S*r-b, den), F(S*r-a, den)),
            (F(c-S*r, den), F(d-S*r, den)))


def fractions(Q):
    out = sorted(F(p, q) for q in range(1, Q+1)
                 for p in range(q+1) if gcd(p, q) == 1)
    for x, y in zip(out, out[1:]):
        assert (y-x)*x.denominator*y.denominator == 1
        assert x.denominator + y.denominator > Q
    return out


def arms(seq, t):
    B = {q: bounds(q, t) for q in {x.denominator for x in seq}}
    L, U = [], []
    a = b = F(0)
    for x in seq[:-1]:
        lo, hi = B[x.denominator][0]
        a, b = max(a, x+lo), max(b, x+hi)
        L.append((a, b))
    a = b = F(1)
    for x in seq[:0:-1]:
        lo, hi = B[x.denominator][1]
        a, b = min(a, x-hi), min(b, x-lo)
        U.append((a, b))
    pieces = {}
    for i, ((a, b), (c, d)) in enumerate(zip(L, reversed(U))):
        if b <= c:
            pieces[i] = a, b, c, d
        else:
            assert a > d
    return pieces


def direct(T, Q, X):
    # t=T/D, x=X/D. In these coordinates the roots are x and x-t.
    # It suffices to check the integers on the two sides of each root.
    for q in range(1, Q+1):
        r = q*X
        s = q*(X-T)
        for p in (r//D, r//D+1, s//D, s//D+1):
            if abs((D*p-r)*(D*p-s)) < D*D:
                return False
    return True


def run(Q):
    seq = fractions(Q)
    first, prev = {}, {}
    tested = passed = rectangles = valid = 0
    for T in range(4*D+1, 4*D+54):
        parts = arms(seq, T)
        keep = set()
        for a, b, c, d in parts.values():
            for X in range(1, D):
                if b <= F(X, D) <= c:
                    keep.add(X)
                else:
                    assert F(X, D) < a or F(X, D) > d
        for X in range(D):
            hit = X in keep and (T-X) % D in keep
            assert hit == direct(T, Q, X)
            tested += 1
            passed += hit

        for e in (3, 4):
            h = F(T, D)-e
            for i, (a, b, c, d) in parts.items():
                for j, (f, g, k, l) in parts.items():
                    if j < i:
                        continue
                    rectangles += 1
                    if b+g <= h <= c+k:
                        key = e, i, j
                        if key in prev:
                            assert prev[key] == T-1
                        else:
                            first[key] = T
                        prev[key] = T
                        valid += 1
                    else:
                        assert h < a+f or h > d+l
    return dict(Q=Q, fractions=len(seq), tested=tested, passed=passed,
                rectangle_tests=rectangles, accepted_tests=valid,
                seen=len(first), longest_run=max(prev[i]-first[i]+1 for i in first))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps([run(q) for q in ORDERS], indent=2))
