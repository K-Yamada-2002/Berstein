"""Construct and check a finite cover of the entire local gap by attained heights."""
from functools import cache, lru_cache
from hashlib import sha256
from fractions import Fraction as Q
import json
import sys

from inner import (A, BANS, BOX, Chart, G, HERE, PAIR, cf, choices, ctx,
                   enclosed, end, legal,
                   mul, physical, plus, shift)

sys.path.insert(0, str(HERE.parent / "2026-12-15-bridge"))
import corner

DONOR = "12211111211213113112112211311211", "1113211223111331222111121211213"
UNIT = 10**42
ERROR = UNIT//10**24


@cache
def side(w):
    assert legal(w)
    low = len(w) % 2 == 0
    return [(a*UNIT//1, -(-b*UNIT//1))
            for a, b in (cf(w, end(ctx(w), p)) for p in (low, not low))]


def near(target, root, spans, error):
    # Try cylinders containing the target, preferring those with a central hit.
    todo = [root]
    for _ in range(2000):
        a, b = todo.pop()
        x, y = spans((a, b))
        lo, hi = x[0][0]+y[0][0], x[1][1]+y[1][1]
        if hi-lo <= error//8:
            return a, b
        left = x[1][1]-x[0][0] > y[1][1]-y[0][0]
        candidates = []
        for d in choices(ctx(a if left else b), True):
            pair = (a+d, b) if left else (a, b+d)
            u, v = spans(pair)
            low, high = u[0][0]+v[0][0], u[1][1]+v[1][1]
            dist = min(high-target, target-low)
            if dist >= -error//8:
                candidates.append((Q(dist, high-low), pair))
        todo.extend(p for _, p in sorted(candidates))
    raise RuntimeError("Search cap reached")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert all(w.startswith(a) and not w.startswith(p) and legal(w)
               for w, a, p in zip(DONOR, A, PAIR))
    params, base, scale = physical()
    ends, _ = Chart(params).gap()
    lower, upper = [plus(base, mul(scale, e)) for e in ends]
    start = (lower[0]-3)*UNIT//1
    stop = -(-(upper[1]-3)*UNIT//1)
    assert 3+Q(start-ERROR, UNIT) > Q("4.343461952988399153")
    gap = cover(start, stop, DONOR, lambda pair: tuple(map(side, pair)), ERROR)
    assert corner.RIDGE == BANS and all(a.startswith(b) for a, b in zip(A, corner.ROOT))
    guard = corner.guards()[-1]
    assert guard["pair"] == "/".join(corner.ROOT) and guard["ceiling"] == "4.343461952988399153"
    print(json.dumps(dict(donor=DONOR, gap=gap, guard=guard, annulus=annulus()), indent=2))


def cover(start, stop, root, spans, error):
    digest = sha256()
    count = 0
    pos = start
    while pos < stop:
        pair = near(pos+3*error//4, root, spans, error)
        assert all(w.startswith(d) and legal(w) for w, d in zip(pair, root))
        # Use the actual minimum on each arm. Only [hi-E,lo+E] is guaranteed.
        (l, h), (u, v) = (x[0] for x in spans(pair))
        assert h+v-error <= pos and pos+error <= l+u+error
        pos = l+u+error
        digest.update(("/".join(pair)+"\n").encode())
        count += 1
    return dict(radius=str(Q(error, UNIT)), witnesses=count, sha256=digest.hexdigest())


def annulus():
    # A single family of witnesses works over the entire q range.
    q = Q("1.145865534"), Q("1.145865536")
    assert enclosed(Chart(BOX).golden()[1], q)

    @lru_cache(20000)
    def tangent(i, w):
        assert w.startswith("111") and legal(w)
        low = len(w[3:]) % 2 == 0
        out = []
        for small in (low, not low):
            x = cf(w[3:], end(ctx(w), small))
            h = shift(G, x, G)
            a, b = mul(q, h) if i else h
            out.append((a*UNIT//1, -(-b*UNIT//1)))
        return out

    def spans(pair):
        return tangent(0, pair[0]), tangent(1, pair[1])

    assert Q(".3819") < G[0]**2
    lo, hi = 229*UNIT//100000, 6*UNIT//1000
    assert lo < G[0]**2*hi
    assert Q(UNIT//5000000, lo) < Q(".0000874")
    return [cover(x, y, ("111", "111"), spans, UNIT//5000000)
            for x, y in ((-hi, -lo), (lo, hi))]


if __name__ == "__main__":
    main()
