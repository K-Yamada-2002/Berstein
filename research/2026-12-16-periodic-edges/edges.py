"""Endpoint dynamics of the 17-ban graph, with rational directed rounding."""
from bisect import bisect_right
from fractions import Fraction as Q
from functools import cache
from itertools import product
import json
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
BANS = set(json.loads((HERE.parent / "2026-12-15-wide-step/ridge.json").read_text())["bans"])
CONTEXTS = {w[:i] for w in BANS for i in range(len(w))}
S = 10**32
Z = isqrt(10*S**4)


# An exact quadratic number is a pair (a,b) for a+b sqrt(10).
def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def times(x, y):
    a, b = x
    c, d = y
    return a*c+10*b*d, a*d+b*c


def inv(x):
    a, b = x
    norm = a*a-10*b*b
    return Q(a, norm), Q(-b, norm)


def scale(n, x):
    return n*x[0], n*x[1]


def bounds(x):
    # Directed integer bounds, in units of 1/S. Z brackets sqrt(10) at scale S^2.
    a, b = x
    p, q = sorted((a*S+b*Q(Z, S), a*S+b*Q(Z+1, S)))
    return p//1, -(-q//1)


def decimal(x, digits=12):
    lo, hi = bounds(x)
    unit = S//10**digits
    assert lo//unit == hi//unit
    k = lo//unit
    return f"{k//10**digits}.{k%10**digits:0{digits}d}"


def plus_int(n, x):
    return n+x[0], x[1]


def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for k in map(int, w):
        a, b, c, d = b, a+k*b, d, c+k*d
    return a, b, c, d


def cf(w, x):
    a, b, c, d = matrix(w)
    return times(plus_int(b, scale(a, x)), inv(plus_int(d, scale(c, x))))


ONE = (1, 0)
PERIOD = "3231"
z = Q(-1, 2), Q(1, 4)
r = Q(-4, 3), Q(2, 3)
R = times((19, 6), (19, 6))


def tangent(x):
    return times(plus(x, scale(-1, z)),
                 times(plus_int(1, times(r, z)), inv(plus_int(1, times(r, x)))))


def legal(w):
    return all(b not in w for b in BANS)


@cache
def ctx(w):
    return max((s for s in CONTEXTS if w.endswith(s)), key=len)


@cache
def choices(s, small):
    # Small fractional value -> largest legal first digit.
    return [d for d in ("321" if small else "123") if legal(s+d)]


@cache
def stem(s, small):
    w = ""
    seen = set()
    while (s, small) != ("31", True):
        assert (s, small) not in seen
        seen.add((s, small))
        digit = choices(s, small)[0]
        w += digit
        s, small = ctx(s+digit), not small
    return w


def states():
    assert len(BANS) == 17 and max(map(len, BANS)) == 10
    assert all(choices(s, True) for s in CONTEXTS)
    assert legal("1221111" + "2"*12) and ctx("1221111" + "2"*12) == ctx("2"*13)
    assert ctx("2"*12) == ctx("2"*13)
    assert not any(set(b) == {"2"} for b in BANS)
    for s in CONTEXTS:
        for small in (False, True):
            stem(s, small)
    seen = {("", 0, "")}
    queue = list(seen)
    for s, p, last in queue:
        for d in choices(s, True):
            key = ctx(s+d), 1-p, (last+d)[-2:]
            if key not in seen:
                seen.add(key)
                queue.append(key)
    sides = sorted(key for key in seen if len(key[-1]) == 2)
    assert len(sides) == 125
    assert matrix(PERIOD) == (7, 9, 24, 31)
    assert cf(PERIOD, z) == z and cf(PERIOD[::-1], r) == r
    assert times(plus_int(31, scale(24, z)), plus_int(31, scale(24, z))) == R
    s = "31"
    cycle = []
    for j, digit in enumerate(PERIOD):
        opts = choices(s, j % 2 == 0)
        assert opts[0] == digit and len(opts) >= 2
        cycle.append((s, opts))
        s = ctx(s+digit)
    assert s == "31"
    # Points added by expanding the periodic set lie above all cuts.
    for j, (_, opts) in enumerate(cycle):
        first_out = span(PERIOD[:j]+opts[1])[0]
        assert bounds(times(R, first_out))[0] > S*65//1000
    assert bounds(R)[1] < 38**2*S
    lengths = [len(stem(s, p == high)) for s, p, _ in sides for high in (0, 1)]
    return dict(sides=len(sides), max_stem=max(lengths), cycle=cycle)


@cache
def end(s, small):
    return cf(stem(s, small), z)


def weight(w, high):
    assert legal(w)
    prefix = w + stem(ctx(w), len(w) % 2 == high)
    _, _, c, d = matrix(prefix)
    v = inv(plus_int(d, scale(c, z)))
    return times(v, v)


def ratio(pair, high):
    x, y = (weight(w, high) for w in pair)
    u = times(y, inv(x))
    if u[1] == 0 and u[0] == 1:
        return ONE
    while bounds(u)[1] < S:
        u = times(u, R)
    while bounds(u)[0] > bounds(R)[1]:
        u = times(u, inv(R))
    if bounds(u)[0]**2 > bounds(R)[1]*S:
        u = times(R, inv(u))
    assert bounds(u)[0] >= S and bounds(u)[1]**2 <= bounds(R)[1]*S
    return u


@cache
def samples(depth):
    """Attained points on one scale. Include both ends of each cylinder."""
    layer = [""]
    for _ in range(depth):
        layer = [w+d for w in layer for d in choices(ctx("31"+w), True)]
    values = []
    for w in layer:
        for small in (False, True):
            x = tangent(cf(w, end(ctx("31"+w), small)))
            if x == (0, 0):
                continue
            lo, hi = bounds(x)
            assert 0 < lo <= hi <= S and hi-lo <= 8
            values.append(lo)
    return sorted(values)


def net(depth, t, stop):
    # The integer p represents an attained point in [p,p+1000000]/S.
    # The bound is checked by rounding each product in both directions.
    out = {0}
    t = times(t, R)
    for _ in range(6):
        l, h = bounds(t)
        for x in samples(depth):
            p = x*l//S
            if p > stop:
                break
            assert (x+8)*h <= S*(p+1000000)
            out.add(p)
        t = times(t, inv(R))
    return sorted(out)


@cache
def span(w):
    s = ctx("31"+w)
    return tuple(tangent(cf(w, end(s, len(w) % 2 == j))) for j in (0, 1))


# Each staircase is a union of origin-based rectangles. Each pair
# specifies the two first excluded cylinders, in increasing x order.
STAIRS = [
    [("32312", "32312")],
    [("32311", "32312")],
    [("32312", "323133")],
    [("32312", "3231212"), ("3232", "32312")],
    [("3232", "32312")],
    [("32312", "3231321")],
    [("32312", "3231212"), ("322", "32312")],
    [("32312", "3231322")],
    [("322", "32312")],
]


@cache
def cut(w):
    # The largest preceding endpoint occurs at the last digit where
    # there is a previous sibling, taking that sibling's maximum.
    prev = None
    for j, d in enumerate(w):
        opts = choices(ctx("31"+w[:j]), j % 2 == 0)
        k = opts.index(d)
        if k:
            prev = w[:j]+opts[k-1]
    assert prev is not None
    a, b = span(prev)[1], span(w)[0]
    assert 0 < bounds(a)[1] < bounds(b)[0] < S*65//1000
    return a, b


@cache
def lines(i):
    steps = STAIRS[i]
    low = [(cut(x)[0], cut(y)[0]) for x, y in steps]
    high = [((0, 0), cut(steps[0][1])[1]), (cut(steps[-1][0])[1], (0, 0))]
    for (a, b), (c, d) in zip(steps, steps[1:]):
        assert bounds(cut(a)[1])[1] < bounds(cut(c)[1])[0]
        assert bounds(cut(d)[1])[1] < bounds(cut(b)[1])[0]
        high.append((cut(a)[1], cut(d)[1]))
    return low, high


def evaluate(line, t):
    return plus(line[0], times(t, line[1]))


def interval(i, t):
    low, high = lines(i)
    l = max((evaluate(line, t) for line in low), key=lambda v: bounds(v)[1])
    h = min((evaluate(line, t) for line in high), key=lambda v: bounds(v)[0])
    for a, b in low:
        v = evaluate((a, b), t)
        assert v == l or bounds(v)[1] < bounds(l)[0]
    for a, b in high:
        v = evaluate((a, b), t)
        assert v == h or bounds(v)[0] > bounds(h)[1]
    return l, h


def quotient(i, t):
    l, h = interval(i, t)
    return times(h, inv(l))


@cache
def factors(q):
    return [bounds(quotient(i, (q, 0)))[0] for i in range(len(STAIRS))]


def chain(x, y, rate, start, stop):
    # The current label is a lower bound for an attained point.
    # Search shortcuts may miss a bridge. Only integer comparisons
    # supporting a positive result are used in the proof.
    low, count = start, 0
    while low*rate < stop*S:
        limit = low*rate//S - 2000000
        assert limit > 0
        best = max(low, y[bisect_right(y, limit)-1])
        for a in x[bisect_right(x, limit//100000):]:
            if a > limit:
                break
            best = max(best, a+y[bisect_right(y, limit-a)-1])
            if (limit-best)*4 < limit-low:
                break
        if best <= low:
            return None
        low = best
        count += 1
    return count


def certify(u, v):
    # Each ratio is a minimum of ratios of positive affine functions.
    # A lower bound at both ends works throughout the slab.
    f = max(min(x, y) for x, y in zip(factors(u), factors(v)))
    rate = (f*u/v)//1
    if rate <= S:
        return None
    jumps = []
    for i in range(len(STAIRS)):
        a, b = interval(i, (u, 0))
        left, right = bounds(a)[1], bounds(b)[0]
        if right*S > rate*left:
            jumps.append((left, right, i))
    # Start at an attained distance and finish one period farther out.
    d = cut("32312")[0]
    seq = [(0, bounds(d)[0], -1), *sorted(jumps), (bounds(times(R, d))[1], 0, -1)]
    for depth in range(2, 7):
        x, y = (net(depth, t, seq[-1][0]) for t in (ONE, (u, 0)))
        total = 0
        for (_, start, _), (stop, _, _) in zip(seq, seq[1:]):
            n = chain(x, y, rate, start, stop)
            if n is None:
                break
            total += n
        else:
            return [str(u), str(v), depth, total, [i for _, _, i in jumps]]
    return None


def cover(u, v, level=0):
    data = certify(u, v)
    if data is not None:
        return [data]
    assert level < 14
    m = (u+v)/2
    return cover(u, m, level+1) + cover(m, v, level+1)


def nonsquare():
    # Coefficients in ascending order of the crossing polynomial
    # U6 * L7 - U7 * L6 on the active pieces.
    def multiply(x, y):
        (a, b), (c, d) = x, y
        return times(a, c), plus(times(a, d), times(b, c)), times(b, d)

    p = multiply(lines(6)[1][2], lines(7)[0][0])
    q = multiply(lines(7)[1][0], lines(6)[0][0])
    c, b, a = [plus(x, scale(-1, y)) for x, y in zip(p, q)]
    assert a != (0, 0)
    x, y = plus(times(b, b), scale(-4, times(a, c)))
    norm = x*x - 10*y*y
    assert norm.denominator % 11 != 0
    assert (norm.numerator - 7*norm.denominator) % 11 == 0
    assert all(i*i % 11 != 7 for i in range(11))
    return str(norm)


def minimum():
    # Outside the crossing, a single specified ratio exceeds 1.00948
    # on each interval. The labels are zero based.
    left = list(map(Q, "1 2.9840625 5.535 6.9521875 7.8025 10.07 18.2896875 19.14".split()))
    for i, (a, b) in enumerate(zip(left, left[1:])):
        assert min(factors(a)[i], factors(b)[i])*100000 > 100948*S
    lo, hi = left[-1], Q("19.16")
    assert min(factors(hi)[7], factors(Q(38))[7])*100000 > 100948*S

    for q in (lo, hi):
        # Verify the active affine expressions throughout by their ends.
        for i, j in [(6, 2), (7, 0)]:
            lower, upper = lines(i)
            t = q, 0
            assert interval(i, t) == (evaluate(lower[0], t), evaluate(upper[j], t))
    def values(q):
        return [bounds(quotient(i, (q, 0))) for i in (6, 7)]
    (a, b), (c, d) = values(lo), values(hi)
    assert a[0] > max(b[1], c[1]) and d[0] > max(b[1], c[1])
    for _ in range(60):
        m = (lo+hi)/2
        c, d = values(m)
        if c[0] > d[1]:
            lo = m
        else:
            assert c[1] < d[0]
            hi = m
    # Even a cross-end overestimate excludes every other candidate
    # on this final bracket of the crossing.
    for i in range(len(STAIRS)):
        if i not in (6, 7):
            assert bounds(interval(i, (hi, 0))[1])[1] < bounds(interval(i, (lo, 0))[0])[0]

    def common(x, y):
        v = decimal(x, 15)
        assert v == decimal(y, 15)
        return v
    ratio_floor = common((lo, 0), (hi, 0))
    gap_floor = common(*(plus_int(-1, quotient(6, (q, 0))) for q in (hi, lo)))
    assert values(lo)[0][1]*100000 < 100948*S
    return dict(phase_floor=ratio_floor, relative_gap_floor=gap_floor,
                discriminant_norm=nonsquare())


def result(pair, high):
    t = ratio(pair, high)
    values = [quotient(i, t) for i in range(len(STAIRS))]
    i = max(range(len(values)), key=lambda j: bounds(values[j])[0])
    assert all(v == values[i] or bounds(v)[1] < bounds(values[i])[0] for v in values)
    return [decimal(t), i, decimal(plus_int(-1, values[i]))]


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    graph = states()
    extremum = minimum()
    slabs = cover(Q(1), Q(38))
    assert slabs[0][0] == "1" and slabs[-1][1] == "38"
    assert all(a[1] == b[0] for a, b in zip(slabs, slabs[1:]))
    entries = {}
    for w in ["", *map("".join, product("123", repeat=4))]:
        pair = "12211"+w[:2], "11132"+w[2:]
        entries["/".join(pair)] = [result(pair, h) for h in (0, 1)]
    print(json.dumps(dict(graph=graph, minimum=extremum, slabs=len(slabs),
                          steps=sum(s[3] for s in slabs),
                          cover=slabs, entries=entries), indent=2))


if __name__ == "__main__":
    main()
