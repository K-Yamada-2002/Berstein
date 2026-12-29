"""Directed Farey checks on surviving length. Only fixed small samples."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import json

if not __debug__:
    raise SystemExit("Run without -O")


def sample(q, N, v=F(0), data=False):
    """Length at t = q + v/N^4 and optionally the frozen events at q."""
    t = q + v/N**4
    assert 4 < t < F(431, 100)
    M = t.denominator * 10**42
    p = int(t * M)
    assert F(p, M) == t
    D = p - 3*M
    span = -(-M//(N*N)) if data else 0
    assert not data or (not v and N >= 100)
    # Motion by eta in t moves each individual endpoint by < eta/10.

    def upper_step(n):
        return -(-M//n)

    same = upper_step(250*N**4)+6  # two ends
    sums = (3*M+125*N**4-1)//(125*N**4)+6
    assert not data or sums < span
    min_den = N
    stable = True

    @lru_cache(None)
    def radii(n):
        a = n*p
        A = (a-isqrt(a*a-4*M*M)-1)//(2*n)
        B = (isqrt(a*a+4*M*M)-a)//(2*n)
        assert A > 1 and B > 1
        return A, B

    def bound(j, n):
        a, b = radii(n)
        return j*M//n+a, -(-j*M//n)-b

    def first():
        l, u = radii(1)
        return (0, 1, 1, 1, l, M-u, (0, 1), (1, 1))

    todo = [(first(), first())]
    pops = leaves = length = slope = count = 0
    hist = Counter()
    while todo:
        x, y = todo.pop()
        pops += 1
        if x[4]+y[4] > D+span or x[5]+y[5] < D-span:
            continue
        if x[1]+x[3] > y[1]+y[3]:
            x, y = y, x
        i, j, k, l, a, b, c, d = x
        m, n = i+k, j+l
        if n > N:
            leaves += 1
            lo, hi = max(a, D-y[5]), min(b, D-y[4])
            if hi >= lo:
                count += 1
                length += hi-lo
            if data:
                assert a+6 < b and y[4]+6 < y[5]
                stable &= a+same < b and y[4]+same < y[5]
                if hi >= lo:
                    min_den = min(min_den, c[1], d[1], y[6][1], y[7][1])
                for idx, end in enumerate((a, b)):
                    for idy, other in enumerate(y[4:6]):
                        delta = end+other-D
                        assert abs(delta) > 6
                        stable &= abs(delta) > sums
                        if delta < 0:
                            slope += 1 if idx == idy else -1
                        if idx == idy:
                            continue
                        h, w = x[6+idx]
                        g, z = y[6+idy]
                        if w == z and (h+g)*M == w*D:
                            # shift (positive by alpha > beta)
                            assert delta > 6
                            if abs(delta*N*N-M) <= 6*N*N:
                                raise ValueError("window boundary")
                            if delta*N*N < M:
                                hist[w] += 1
            continue
        assert k*j-i*l == 1
        e, f = bound(m, n)
        if data:
            stable &= min(b-a, abs(b-f), abs(a-e), abs(a-f), abs(b-e)) > same
        if a <= min(b, f):
            if data:
                assert abs(b-f) > 6
            todo.append(((i, j, m, n, a, min(b, f), c, d if b < f else (m, n)), y))
        if max(a, e) <= b:
            if data:
                assert abs(a-e) > 6
            todo.append(((m, n, k, l, max(a, e), b, c if a > e else (m, n), d), y))

    result = dict(v=str(v), nodes=pops, leaves=leaves, boxes=count,
                  grid=M, upper=length, lower=max(0, length-6*count))
    if data:
        assert count == 0 or result['lower'] > 0
        result.update(slope=slope, pairs=sum(hist.values()),
                      min_den=min_den, stable=stable,
                      monotone=stable and 5*min_den**2*abs(slope) > count)
        if hist:
            # Quantile endpoints are integers. No numerical power estimates.
            w = sorted(hist.elements())
            result.update(smallest=w[0], median=[w[(len(w)-1)//2], w[len(w)//2]], largest=w[-1])
    return result


def group(q, N):
    at = sample(q, N, data=True)
    v = F(1, 50)
    left, right = sample(q, N, -v), sample(q, N, v)

    def lt(x, y):
        return x['upper'] * y['grid'] < y['lower'] * x['grid']
    assert at["stable"] and at["monotone"]
    assert (lt(left, at) and lt(at, right)) or (lt(right, at) and lt(at, left))
    assert not at['monotone'] or (at['slope'] > 0) == lt(left, at)
    return dict(q=str(q), N=N, at=at, left=left, right=right, increasing=lt(left, at))


if __name__ == "__main__":
    print(json.dumps([group(q, n) for q in [F('4.1'), F('4.3')]
                      for k in range(2, 9) for n in ([10**k, 3*10**k] if k < 8 else [10**k])], indent=2))
