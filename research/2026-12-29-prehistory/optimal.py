"""Sharp single- and multiple-guard losses at every prescribed minimum length."""
from fractions import Fraction as F
from math import isqrt
import json

from envelope import A, B, P, X, Y, bounds, check, compare, left, right, base


def parameters(N):
    assert N >= 11
    if N < 16:
        k, e = 7, min(9, N-4)
    elif N < 23:
        k, e = 10, 12
    else:
        j, t = divmod(N-23, 8)
        k = 13+4*j if t < 2 else 14+4*j
        e = k if t < 2 else k+2
    return k, N+1-k, e


def finite(N):
    lo, hi = bounds(X, Y)

    def loss(x, y):
        a, b = bounds(x, y)
        return lo-b, hi-a
    k, n, e = parameters(N)
    assert k <= e <= N-4 and n == N+1-k
    fx = loss(left(k), Y)
    hy = loss(X, right(n))
    cost = fx[1]+hy[1]
    assert min(fx[0], hy[0]) > 0 and cost < F("0.00000055")
    assert compare(left(k), left(e)) == 0
    if k > 7:
        assert loss(left(k-1), Y)[0] > cost
    assert loss(X, right(N-e))[0] > cost
    if N >= 23:
        assert compare(right(n), right(n+1)) < 0
    return [k, n, e]


def normalized(a, path):
    """Enclose lambda^(2j) times the loss after inserting j periods.
    The two positive endpoints here are independent of j >= 0."""
    u, w = path
    assert u.startswith(a) and len(a) % 2 == 0

    def enclose(v, p):
        return base.G.q.enclosure((tuple(map(int, v)), tuple(map(int, p))))

    z0, z1 = enclose("", P)
    t0, t1 = enclose(u[len(a):], w)
    assert t1 < z0

    def denominator(s, z):
        _, _, c, d = base.G.q.matrix(map(int, s))
        return c*z+d

    scale = 10**76
    root = isqrt(10*scale*scale)
    l, h = (19+6*F(root+i, scale) for i in (0, 1))
    # alpha=(D1-D0/lambda)/(lambda-1/lambda).
    r0, r1 = denominator(a, t0), denominator(a, t1)
    s0, s1 = denominator(a+P, t0), denominator(a+P, t1)
    low = (s0-r1/l)/(h-1/h)
    high = (s1-r0/h)/(l-1/l)
    assert 0 < low <= high
    mn = (z0-t1)/(denominator(a, z1)*max(r1, high))
    mx = (z1-t0)/(denominator(a, z0)*min(r0, low))
    assert 0 < mn <= mx
    return mn, mx


def infinite(N):
    k, n, e = parameters(N)
    assert parameters(N+8) == (k+4, n+4, e+4)
    assert k-1 >= 10 and N-e >= 12
    assert compare(left(k), left(e)) == 0
    assert compare(right(n), right(n+1)) < 0
    f, h = normalized(A, left(k)), normalized(B, right(n))
    prev = normalized(A, left(k-1))
    last = normalized(B, right(N-e))
    lower, upper = f[0]+h[0], f[1]+h[1]
    assert 0 < upper < min(prev[0], last[0])
    assert min(prev[0], last[0]) > F("1.08")*upper
    ratio_lo = 1+min(f[0]/h[1], h[0]/f[1])
    ratio_hi = 1+min(f[1]/h[0], h[1]/f[0])
    assert F("1.007") < ratio_lo <= ratio_hi < F("1.64")
    decimal = base.G.q.decimal_bound
    return dict(k=k, n=n, e=e,
                loss=[decimal(lower, 25), decimal(upper, 25, True)],
                ratio=[decimal(ratio_lo, 6), decimal(ratio_hi, 6, True)])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    certificate = check()
    certificate["finite"] = {str(N):finite(N) for N in range(11, 32)}
    certificate["periodic"] = {str(N):infinite(N) for N in range(32, 40)}
    print(json.dumps(certificate, indent=2))
