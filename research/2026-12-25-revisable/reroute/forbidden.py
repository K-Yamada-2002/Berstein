"""Rule out four active strings for every corrected strategy."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256

from active import A, D, N, Q, UNIT, W, extrema

WORDS = (
    (17, "31321131211231323"),
    (17, "313211213112313231"),
    (30, "132112131123132313"),
    (32, "323132113121123132"),
)
SPECIAL = (343849, 38, 1, 2, "321131211231323")


def residuals(path, first=7):
    # bins[p, g] lists all unearned intervals after p, for
    # a fixed pair of states and a fixed orientation.
    bins = defaultdict(list)
    with path.open() as f:
        for line in f:
            if int(line.split(" ", 1)[0]) < first:
                continue
            p, idx, *band = map(int, line.split())
            g, k = divmod(idx, W)
            row = bins[p, g]
            assert not row or row[-1][0] < k
            row.append((k, band))
    return bins


def compatible(c, k, side, flip, x, y, other, z):
    # The full remaining word fixes an outer interval for one axis.
    # Solve for the other, then look up the ordered four-digit cylinders.
    if side and flip:
        x, y = UNIT-y, UNIT-x
    cuts = c.cuts[k:k+2]
    if side:
        lo = min(((p+Q)*z*UNIT-p*y*D)//(Q*D) for p in cuts)
        hi = max(((p+Q)*(z+1)*UNIT-p*x*D)//(Q*D) for p in cuts)+1
    else:
        lo = min(((p+Q)*z*UNIT-Q*y*D)//(p*D) for p in cuts)
        hi = max(((p+Q)*(z+1)*UNIT-Q*x*D)//(p*D) for p in cuts)+1
    intervals = c.opposite(other, 0 if side else flip)
    i = bisect_left(intervals, (hi+1,))
    return i > 0 and intervals[i-1][1] >= lo


def landings(c, bins, limits, origin, text):
    word = tuple(map(int, text))
    history = [origin]
    for d in word:
        i = history[-1]
        assert c.active[i] & (1 << d)
        history.append(c.adj[i][d-1])
    for s in range(7):
        p = len(word)-s
        assert p >= 5
        if p >= 19:
            continue
        for t in (history[s], c.part[history[s]]):
            if t < 0 or not c.active[t] & (1 << word[s]):
                continue
            x, y = c.coordinate(t, word[s:], history[-1])
            for other in range(N):
                if s:
                    limit = limits[t, other].get((origin, word[:s]), 0)
                    if not limit:
                        continue
                for side, (i, j) in enumerate(((t, other), (other, t))):
                    for flip in (0, 1):
                        g = (i*N+j)*2+flip
                        for k, band in bins[p, g]:
                            if s and limit < (F(c.cuts[k], Q) if side else F(Q, c.cuts[k+1])):
                                continue
                            for a, b in zip(band[::2], band[1::2]):
                                for z in range(a, b):
                                    if compatible(c, k, side, flip, x, y, other, z):
                                        yield g*W+k, z, side, s, text[s:]


@lru_cache(None)
def width(c, i, word, t):
    # Rational exterior bounds as in Controller.width_bounds,
    # now using 32 subintervals of the incoming shape.
    _, _, _, lo, hi, m, M, u, U = c.states[i]
    a, b, l, r = 0, 1, 1, 0
    for d in word:
        a, b, l, r = a*d+b, a, l*d+r, l
    _, _, _, _, _, p, P, v, V = c.states[t]

    def bound(s, z, lower, upper, x, y):
        n = (y-x)*(Q*Q+s*lower)*(Q*Q+s*upper)
        f = (upper-lower)*(Q*(Q*l+r*x)+z*(Q*a+b*x))
        return F(n, f*(Q*(Q*l+r*y)+z*(Q*a+b*y)))

    grid = [lo+(hi-lo)*k//32 for k in range(33)]
    low = min(bound(s, z, m, U, P, v) for s, z in zip(grid, grid[1:]))
    high = max(bound(z, s, M, u, p, V) for s, z in zip(grid, grid[1:]))
    assert 0 < low <= high
    return low, high


def special(c, bins):
    # This is the one remaining landing after applying flags.txt.
    idx, z, side, _, text = SPECIAL
    g0, k0 = divmod(idx, W)
    i, j = divmod(g0//2, N)
    assert (i, j, g0 % 2, k0, z, side) == (9, 32, 0, 269, 38, 1)
    assert (k0, [z, z+1]) in bins[15, g0]
    assert all(k != k0 for k, _ in bins[16, g0])
    q = tuple(map(int, text))
    assert len(q) == 15
    r0, r1 = [F(x, Q) for x in c.cuts[k0:k0+2]]
    tested = near = 0
    for a in range(1, 9):
        v = q[:a]
        dest = j
        for d in v:
            assert c.active[dest] & (1 << d)
            dest = c.adj[dest][d-1]
        for y in (dest, c.part[dest]):
            if y < 0 or c.adj[y][q[a]-1] < 0:
                continue
            wy, WY = width(c, j, v, y)
            y0, y1 = c.coordinate(j, v, y)
            for b in range(9-a):
                for w, end in c.words(i, b, False):
                    for x in (end, c.part[end]):
                        if x < 0:
                            continue
                        tested += 1
                        wx, WX = width(c, i, w, x)
                        x0, x1 = c.coordinate(i, w, x)
                        s0, s1 = r0*wy/WX, r1*WY/wx
                        parity = (a+b) % 2
                        for swap in (0, 1):
                            g = 2*(y*N+x if swap else x*N+y)+parity
                            t0, t1 = (1/s1, 1/s0) if swap else (s0, s1)
                            group = bins[15-a, g]
                            pos = bisect_left(c.cuts, t0*Q)-1
                            for k, band in group[bisect_left(group, (pos,)):]:
                                if c.cuts[k] > t1*Q:
                                    break
                                for l, h in zip(band[::2], band[1::2]):
                                    near += 1
                                    if (b+parity*swap) % 2:
                                        l, h = D-h, D-l
                                    xl = F(x0, UNIT)+wx*l/D
                                    yl = F(y0, UNIT)+wy*l/D
                                    xh = F(x1, UNIT)-wx*(D-h)/D
                                    yh = F(y1, UNIT)-wy*(D-h)/D
                                    low = min((xl+r*yl)/(1+r) for r in (r0, r1))
                                    high = max((xh+r*yh)/(1+r) for r in (r0, r1))
                                    assert low > F(z+1, D) or high < F(z, D)
    return dict(hands=tested, compatible_bands=near, survivors=0)


def screen(c, path, stats, flags, lower):
    limits = c.width_bounds()
    assert all(set(len(w) for _, w in m) <= set(range(1, 7)) for m in limits.values())
    bins = residuals(path)
    sizes = []
    left = []
    ban = set()
    for i, text in WORDS:
        ban.add((i, tuple(map(int, text))))
        cases = list(landings(c, bins, limits, i, text))
        sizes.append(len(cases))
        for idx, z, side, s, rest in cases:
            if s < flags.get((idx, z, side), 8):
                left.append((idx, z, side, s, rest))
    assert left == [SPECIAL]
    extra = special(c, bins)
    old, _, _ = c.landing(path, stats, limits)
    nodes, edges = c.machine(old)
    blocked = {v for v, (_, w, h) in enumerate(nodes)
               if any((h[j], w[j:]) in ban for j in range(len(w)))}
    keep = [(i, d, j) for i, d, j in edges if i not in blocked and j not in blocked]
    assert not any(v < 34 for v in blocked)
    result = extrema(nodes, keep, 76)
    assert F(result['arm'], A)+F(2, 2**79) < lower
    digest = sha256(''.join(f'{i} {d} {j}\n' for i, d, j in keep).encode()).hexdigest()
    return dict(landings=sizes, remaining=left, special=extra,
                blocked=len(blocked), edges=len(keep), graph_sha256=digest,
                rounds=76, denominator=A, bounds=result)
