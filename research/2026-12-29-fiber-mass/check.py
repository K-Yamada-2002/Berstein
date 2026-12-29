"""Directed length bounds in cylinder rectangles, for fixed finite orders only."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt
import json

M = 10**36


def survivor(t, order, inner):
    # A forbidden interval has a rational center and two quadratic radii.
    # Compute both ends in grid units, from below for the left endpoint
    # and from above for the right when requesting inner survivors.
    p = int(t*M)
    assert F(p, M) == t
    gaps = []
    for n in range(1, order+1):
        a = n*p
        r = a*a-4*M*M
        u = isqrt(r)
        v = isqrt(a*a+4*M*M)
        # Both radicals lie in [floor, floor+1].
        for j in range(n+1):
            if gcd(j, n) != 1:
                continue
            z = 2*j*M+a
            if inner:
                lo, hi = (z-v-1)//(2*n), -(-(z-u)//(2*n))
            else:
                lo, hi = -(-(z-v)//(2*n)), (z-u-1)//(2*n)
            assert lo < hi
            gaps.append((lo, hi))
    result = []
    end = 0
    for lo, hi in sorted(gaps):
        if lo > end:
            result.append((end, lo))
        end = max(end, hi)
    assert end >= M
    return result


def simultaneous(t, order, inner):
    s = int((t-3)*M)
    left = survivor(t, order, inner)
    right = [(s-h, s-l) for l, h in reversed(left)]
    i = j = 0
    while i < len(left) and j < len(right):
        a, b = left[i]
        c, d = right[j]
        if max(a, c) < min(b, d):
            yield max(a, c), min(b, d)
        i += (b <= d)
        j += (d <= b)


def stop(x, H, order):
    """Check the exact local identity and the denominator cutoff of (10)."""
    z = x
    p, q = 0, 1
    a, b = 1, 0
    w = []
    while q < H:
        i = int(1/z)
        z = 1/z-i
        assert 1 <= i <= 4 and z > 0
        w.append(i)
        p, q = q, p+i*q
        a, b = b, a+i*b
    assert H <= q <= 5*H and q*(q+p) <= 100*H**2
    assert x == F(b, q)+(-1)**len(w)*z/(q*(q+p*z))
    # Continue one convergent at a time on the actual suffix.
    # Every test at suffix order Y is also required on the full arm.
    c, d = 1, 0
    g, h = 0, 1
    bound = order//(20*H)
    while h <= bound:
        assert q*h+p*d <= 2*q*h <= order
        i = int(1/z)
        z = 1/z-i
        assert 1 <= i <= 4 and z > 0
        c, d = d, c+i*d
        g, h = h, g+i*h
    return tuple(w)


def distribution(t, order, H, pieces):
    dist = Counter()
    s = t-3
    for i, j in pieces:
        l, u = F(i, M), F(j, M)
        x, y = stop(l, H, order), stop(s-u, H, order)
        assert x == stop(u, H, order) and y == stop(s-l, H, order)
        dist[x, y] += j-i
    assert all(dist[y, x] == n for (x, y), n in dist.items())
    assert sum(dist.values()) == sum(j-i for i, j in pieces)
    return dist


def sample(t, order):
    inside = list(simultaneous(t, order, True))
    outside = list(simultaneous(t, order, False))
    low, high = (sum(j-i for i, j in s) for s in (inside, outside))
    assert 0 < low <= high < low+10**6
    levels = []
    for H in (4, 8, 16):
        a, b = [distribution(t, order, H, s) for s in (inside, outside)]
        assert a.keys() == b.keys() and all(a[k] <= b[k] for k in a)
        # Sums of squared finite probabilities, enclosed on a decimal grid.
        lo = sum(x*x for x in a.values()) * 10**12 // (high*high)
        hi = -(-sum(x*x for x in b.values()) * 10**12 // (low*low))
        assert 0 < lo <= hi <= lo+2, (t, order, H, lo, hi)
        levels.append([H, len(a), lo, hi])
    return dict(t=str(t), N=order, length=[low, high], cylinders=levels)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(dict(grid=M, cases=[
        sample(F(t), N) for N in (320, 480)
        for t in ("4.1", "4.3", "4.311", "4.32", "4.38")
    ]), indent=2))
