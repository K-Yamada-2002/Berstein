"""Second certification of the marking step, independent of the path filters.

Arguments are a directory with the fixed chart and bres, and an alarm
file produced by plan.make_plan. No other project module is imported.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
Q, U = 2**40, 2**80
N, W, D = 42, 419, 208


def product(w):
    # Evaluate the full word from the innermost digit outwards.
    a, b, c, d = 1, 0, 0, 1
    for h in reversed(w):
        a, b, c, d = c, d, a+h*c, b+h*d
    assert abs(a*d-b*c) == 1
    return a, b, c, d


class Chart:
    def __init__(self, folder):
        src = (folder/'chart').read_bytes()
        assert sha256(src).hexdigest() == '8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
        data = [tuple(map(int, row.split())) for row in src.splitlines()]
        assert data[0] == (N, W, D, 64, Q) and len(data) == N+3
        self.adj = [a[:3] for a in data[1:1+N]]
        self.box = [a[3:] for a in data[1:1+N]]
        self.ratio = data[-2][::64]
        self.menu = data[-1]
        assert len(self.ratio) == W+1 and self.ratio[-1] == Q
        self.ordinary = [{i} if i<34 else {j for j in range(34) if self.menu[j] == i}
                         for i in range(N)]
        assert all(self.ordinary)

    def ends(self, i):
        yield i
        if self.menu[i] >= 0:
            yield self.menu[i]

    def follow(self, i, w):
        for h in w:
            i = self.adj[i][h-1]
            assert i >= 0
        return i

    def diameter(self, i, j, u):
        # Ratio of physical lengths after word u from i ending at j.
        # On each half of the shape box, bound only the shape variable
        # separately in the two positive factors of the quotient.
        a, b, c, d = product(u)
        r, s, x0, x1, y0, y1 = self.box[i]
        _, _, l0, l1, h0, h1 = self.box[j]

        def bound(l, h, x, y, p, q, plus):
            def denom(t):
                return Q*(c*t+d*Q)+h*(a*t+b*Q)
            num = U*(q-p)*(Q*Q+l*x)*(Q*Q+l*y)
            den = (y-x)*denom(p)*denom(q)
            return (num+den-1)//den if plus else num//den

        z = (r+s)//2
        halves = [(r, z), (z, s)]
        low = min(bound(l, h, x0, y1, l1, h0, False) for l, h in halves)
        high = max(bound(h, l, x1, y0, l0, h1, True) for l, h in halves)
        assert 0 < low <= high
        return low, high

    @lru_cache(None)
    def interval(self, i, w):
        # Use exact continued fractions at both ends of the terminal box.
        j = self.follow(i, w)
        _, _, a, _, _, b = self.box[j]
        def descend(t):
            z = F(t, Q)
            for d in reversed(w):
                z = 1/(d+z)
            return z
        x, y = sorted([descend(a), descend(b)])
        l, h, p, P, q, B = (F(z, Q) for z in self.box[i])
        def normalize(t, r, m, v):
            t = min(v, max(m, t))
            f = lambda z: z/(1+r*z)
            return U*(f(t)-f(m))/(f(v)-f(m))
        low, high = normalize(x,l,P,B), normalize(y,h,p,q)
        assert 0 <= low <= high <= U
        return low.__floor__(), high.__ceil__()

    @lru_cache(None)
    def partner(self, i, flip):
        def strings(j, w):
            if len(w) == 4:
                a, b = self.interval(i, w)
                yield (U-b, U-a) if flip else (a,b)
            else:
                for h, k in enumerate(self.adj[j], 1):
                    if k >= 0:
                        yield from strings(k, w+(h,))
        v = sorted(strings(i, ()))
        assert all(b <= d for (_, b), (_, d) in zip(v, v[1:]))
        return v


def widths(chart, rules):
    """Scan all words forward, test their literal terminal substrings."""
    smallest = [[2*U]*9 for _ in range(N)]
    largest = defaultdict(int)
    by_end = defaultdict(list)
    for n, (src, trigger, core, _) in enumerate(rules):
        for length in range(3, 8):
            prefix = trigger+core[:length]
            by_end[chart.follow(src[0], prefix)].append((n, length, src, trigger, prefix))
    seen = 0
    def walk(states, w):
        nonlocal seen
        i, j, k = states[0], states[-1], len(w)
        match = []
        for n, length, src, trigger, prefix in by_end[j]:
            if k <= length or w[-len(prefix):] != prefix:
                continue
            start = states[k-len(prefix)]
            if not chart.ordinary[start].isdisjoint(src):
                match.append((n, length))
        for t in chart.ends(j):
            seen += 1
            l, h = chart.diameter(i, t, w)
            smallest[t][k] = min(smallest[t][k], l)
            for n, length in match:
                key = n, length, t, k
                largest[key] = max(largest[key], h)
        if k < 8:
            for d, j2 in enumerate(chart.adj[j], 1):
                if j2 >= 0:
                    walk(states+(j2,), w+(d,))
    for i in range(N):
        walk((i,), ())
    allowed = defaultdict(int)
    c = chart.ratio[0]
    for (n, length, t, k), x in largest.items():
        for other in range(N):
            y = min(smallest[other][:9-k])
            if y == 2*U:
                continue
            # Outward upper bound U times x/(y*minimum ratio).
            v = (U*Q*x+c*y-1)//(c*y)
            if v*Q >= U*c:
                key = n, length, t, other
                allowed[key] = max(v, allowed[key])
    assert all(len(rules[n][2])-s >= 5 for n, s, t, b in allowed)
    return seen, allowed


def feasible(q, side, sign, tail, partner, z):
    # Find first opposite cylinder whose top projection could reach z.
    a, b = tail
    if side and sign:
        a, b = U-b, U-a
    def above(x, y, height, r):
        if side:
            x, y = y, x
        return D*(Q*x+r*y)-(Q+r)*height*U
    l, h = 0, len(partner)
    while l < h:
        m = (l+h)//2
        if max(above(b,partner[m][1],z,r) for r in q) >= 0:
            h = m
        else:
            l = m+1
    return l < len(partner) and min(above(a,partner[l][0],z+1,r) for r in q) <= 0


def audit(folder, path):
    chart = Chart(folder)
    data = path.read_bytes()
    digest = sha256(data).hexdigest()
    stream = iter(data.splitlines())
    active = tuple(map(int, next(stream).split()))
    rules = []
    for _ in range(int(next(stream))):
        m, *src, before, core, post = next(stream).decode().split()
        assert len(src) == int(m)
        read = lambda s: () if s == '-' else tuple(map(int, s))
        tails = tuple(map(read, post.split(',')))
        rules.append((tuple(map(int,src)), read(before), read(core), tails))
    total = int(next(stream))
    covered = set(tuple(map(int, line.split())) for line in stream)
    assert len(covered) == total
    # Use the narrower cylinder including any final unmonitored letters.
    visits, allowed = widths(chart, rules)
    tests = defaultdict(list)
    for n, (src, trigger, core, tails) in enumerate(rules):
        states = {chart.follow(i, trigger) for i in src}
        assert len(states) == 1 and len(core) > 8
        j, = states
        for s, digit in enumerate(core[:8]):
            assert active[j] & (1 << digit)
            for t in chart.ends(j):
                if chart.adj[t][digit-1] < 0:
                    continue
                assert active[t] & (1 << digit)
                if s >= 3 and not any((n,s,t,k) in allowed for k in range(N)):
                    continue
                length = len(core)-s
                assert 5 <= length <= 18
                targets = [chart.interval(t,core[s:]+post) for post in tails]
                tests[length,t].append((n,s,targets))
            j = chart.adj[j][digit-1]
    count, considered = Counter(), 0
    h = sha256()
    with (folder/'bres').open('rb') as source:
        for line in source:
            h.update(line)
            p, idx, *band = map(int, line.split())
            g, k = divmod(idx, W)
            a, sign = divmod(g, 2)
            i, j = divmod(a, N)
            q = chart.ratio[k:k+2]
            for side, (t, other) in enumerate(((i,j), (j,i))):
                for n, s, targets in tests.get((p,t), ()):
                    if s >= 3:
                        limit = allowed.get((n,s,t,other), 0)
                        if (limit*Q < q[0]*U if side else limit*q[1] < Q*U):
                            continue
                    opp = chart.partner(other, 0 if side else sign)
                    for x, y in zip(band[::2], band[1::2]):
                        for z in range(x,y):
                            considered += 1
                            if any(feasible(q, side, sign, tail, opp, z) for tail in targets):
                                key = idx, z, side, s, n
                                assert key in covered, key
                                count[n] += 1
    assert h.hexdigest() == '3f81a05b2bf7be8916d799b8fe843f592fa6e390abbf4ddd9cee9388e85a9935'
    return dict(plan_sha256=digest, marks=total, paths=visits,
                width_combinations=len(allowed), unit=U, height_tests=considered,
                counts=[count[i] for i in range(len(rules))], required=sum(count.values()))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print(json.dumps(audit(Path(sys.argv[1]), Path(sys.argv[2])), indent=2))
