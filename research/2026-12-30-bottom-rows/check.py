"""Independent small checks of the formulas. No numerical tolerances."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

from stationary import enumerate_pairs, matrix, mul, I


def fraction(w, tail):
    for k in reversed(w):
        tail = 1 / (k+tail)
    return tail


def pool(N):
    for q in range(N, 2*N+1):
        for p in range(1, q):
            if gcd(p, q) != 1:
                continue
            a, b = q, p
            w = []
            while b:
                k, rem = divmod(a, b)
                w.append(k)
                a, b = b, rem
            for word in (w, w[:-1]+[w[-1]-1, 1]):
                if max(word) <= 4:
                    yield p, q, tuple(word[::-1])


def inv(B):
    a, b, c, d = B
    k = a*d-b*c
    assert abs(k) == 1
    return (k*d, -k*b, -k*c, k*a)


def lift(B, H, w):
    return mul(inv(B), mul((-1, w, 0, 1), H))


def direct(P, Q, j, cap):
    for left, right in ((P, Q), (Q, P)):
        for i, k in enumerate(left):
            if k < 3:
                continue
            inward = left[:i][::-1]+(j,)+right
            for e1 in (F(0), F(1)):
                for e2 in (F(0), F(1)):
                    v = k+fraction(left[i+1:], e1)+fraction(inward, e2)
                    if v > cap:
                        return False
    return True


def small(n):
    N = 2**n
    W = list(pool(N))
    hits = Counter()
    cases = 0
    for c, d, P in W:
        for e, f, Q in W:
            if (len(P)+len(Q)) % 2 == 0 or e <= c:
                continue
            u = e-c
            if 100000*n*u < N or n*u > 100*N:
                continue
            if d <= f or 5*(d-f) < 2*u or 7*(d-f) > 3*u:
                continue
            cases += 1
            z = F(d-f, u)
            x, y = fraction(P, z), fraction(Q, z)
            B, H = matrix(P), matrix(Q)
            L = lift(B, H, x+y)
            k = u / (c*z+d)
            assert L == (1+k*z, -k*z*z, k, 1-k*z)
            # Check the determinant relation also away from the stationary value.
            w = F(11, 10)
            l = lift(B, H, w)
            a, b, g, h = (v-i for v, i in zip(l, I))
            assert abs(a*h-b*g) == abs((c*f-e*d)*(w-x-y))
            for j in (3, 4):
                t = j+x+y
                if F("4.08") <= t <= F("4.54") and direct(P, Q, j, t-F(20, N*N)):
                    hits[t] += 1
    assert enumerate_pairs(n) == hits
    print("checked by reversed fractions", len(W), cases, sum(hits.values()))


def sharp():
    for n in range(100):
        W = (2,)*n
        B = matrix((1,)+W+(1, 2, 1)+W)
        H = matrix((1,)+W+(2, 2)+W)
        sign = (-1)**n
        assert tuple(v-w for v, w in zip(B, H)) == (sign, -sign, 2*sign, 0)
        d = B[-1]
        w = F(B[1]+H[1], d)
        assert d == w.denominator and d % 2
        assert lift(B, H, w) == (1, 0, F(-2*sign, d), 1)
        for p in (-1, 0, 1):
            v = w+F(p, d**3)
            a, b, c, e = (x-y for x, y in zip(lift(B, H, v), I))
            assert 1 <= d*d*(a*a+b*b+c*c+e*e) <= 16
            if n >= 3:
                assert F("1.40") < v < F("1.42")
    print("sharp family 0..99 with both end perturbations")


def alternate():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"2026-12-28-projective"))
    from roots import Table, BASE, competitors, background
    t = Table()
    assert t.labels[3] == "2" and t.edges[3][1] == 3
    row = t.address(3, 3, 1, 11)
    assert row == 815 and (5, 35) in t.rows[row]
    assert 2*t.cuts[11] < t.unit == 2*t.cuts[12] and t.rho[3] > 0
    guard, costs = competitors(t, "133", "11113")
    assert guard < BASE
    print("projective cell", row, "competitors", len(costs), "cap", background())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("use assertions")
    sharp()
    alternate()
    small(5)
