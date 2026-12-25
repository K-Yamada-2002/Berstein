"""Necessary conditions on long runs in a realization using minimum ranks.

The pass number in the unearned file is the last failed level for some
atoms. All interval tests round outwards. Python 3.10+, standard library.
"""
from bisect import bisect_left
from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256

Q = 1 << 40
N, W, D = 42, 419, 208
UNIT = 10**10
A = 10**34


class Controller:
    def __init__(self, graph, stats):
        lines = graph.read_text().splitlines()
        assert tuple(map(int, lines[0].split())) == (N, W, D, 64, Q)
        self.states = [list(map(int, line.split())) for line in lines[1:N+1]]
        self.adj = [s[:3] for s in self.states]
        self.cuts = list(map(int, lines[N+1].split()[::64]))
        self.part = list(map(int, lines[N+2].split()))
        assert len(self.part) == N and len(lines) == N+3
        assert len(self.cuts) == W+1 and self.cuts[-1] == Q
        self.active = [stats['active'].get(str(i), 0) for i in range(N)]
        for i, a in enumerate(self.adj):
            for d, j in enumerate(a, 1):
                assert j < 34
                if self.active[i] & (1 << d):
                    assert j >= 0 and self.active[j]
            t = self.part[i]
            if t >= 0:
                assert i < 34 <= t
                for d, k in enumerate(self.adj[t], 1):
                    if k >= 0:
                        assert k == a[d-1]
                        if self.active[i] & (1 << d):
                            assert self.active[t] & (1 << d)

    def width_bounds(self):
        # The hand can be empty on either axis. Its first digit may have
        # been read in a restricted state. All later ones are ordinary.
        mn = defaultdict(lambda: F(2))
        high = defaultdict(F)
        c = F(self.cuts[0], Q)
        for source in range(N):
            _, _, _, lo, hi, m, M, u, U = self.states[source]

            def visit(j, k, a, b, l, r, path):
                # x -> (a+b*x)/(l+r*x)
                for t in (j, self.part[j]):
                    if t < 0:
                        continue
                    _, _, _, _, _, p, P, v, V = self.states[t]

                    def bound(s, z, lower, upper, x, y):
                        n = (y-x)*(Q*Q+s*lower)*(Q*Q+s*upper)
                        f = (upper-lower)*(Q*(Q*l+r*x)+z*(Q*a+b*x))
                        return F(n, f*(Q*(Q*l+r*y)+z*(Q*a+b*y)))

                    dn = bound(lo, hi, m, U, P, v)
                    up = bound(hi, lo, M, u, p, V)
                    assert 0 < dn <= up and dn <= 1
                    mn[t, k] = min(dn, mn[t, k])
                    if self.active[t]:
                        for e in range(len(path)):
                            origin = path[e][0]
                            word = tuple(d for _, d in path[e:])
                            key = origin, word, t, k
                            high[key] = max(high[key], up)
                if k < 8:
                    for d, h in enumerate(self.adj[j], 1):
                        if h < 0:
                            continue
                        # Only cuts strictly inside the hand are needed.
                        z = path+[(j, d)] if k and self.active[j] & (1 << d) else []
                        visit(h, k+1, a*d+b, a, l*d+r, l, z)

            visit(source, 0, 0, 1, 1, 0, [])

        out = defaultdict(dict)
        for b in range(N):
            other = [min(mn[b, j] for j in range(9-k)) for k in range(9)]
            for (v, w, t, k), upper in high.items():
                if other[k] > 1:
                    continue
                d = upper/(c*other[k])
                if d >= c:
                    out[t, b][v, w] = max(out[t, b].get((v, w), 0), d)
        assert max(len(w) for h in out.values() for v, w in h) == 6
        return out

    def coordinate(self, i, word, j):
        # Interval for the increasing normalized position A_r(F_word(x)).
        _, _, _, lo, hi, m, M, b, B = self.states[i]
        a, c, r, s = 0, 1, 1, 0
        for d in word:
            a, c, r, s = a*d+c, a, r*d+s, r

        def image(x):
            return Q*(a*Q+c*x), r*Q+s*x

        p, q = image(self.states[j][5]), image(self.states[j][8])
        if len(word) % 2:
            p, q = q, p

        def val(z, m, b, h):
            t, f = z
            return (t-m*f)*(Q*Q+h*b)*UNIT, (b-m)*(Q*Q*f+h*t)

        a0, a1 = val(p, M, B, lo)
        b0, b1 = val(q, m, b, hi)
        assert a1 > 0 and b1 > 0
        l, h = max(0, a0//a1), min(UNIT, -(-b0//b1))
        assert l <= h
        return l, h

    @lru_cache(None)
    def words(self, i, n, active):
        if n == 0:
            return [((), i)]
        q = []
        for d, j in enumerate(self.adj[i], 1):
            if j < 0 or (active and not self.active[i] & (1 << d)):
                continue
            for w, dest in self.words(j, n-1, active):
                q.append(((d,)+w, dest))
        return q

    @lru_cache(None)
    def opposite(self, i, flip):
        r = sorted(self.coordinate(i, u, v) for u, v in self.words(i, 4, False))
        assert all(a[1] <= b[1] for a, b in zip(r, r[1:]))
        if flip:
            return [(UNIT-b, UNIT-a) for a, b in reversed(r)]
        return r

    def landing(self, path, stats, upper):
        # Every rank j >= 11 occurs among the residuals of pass j-1.
        rank = defaultdict(lambda: 10)
        seen, atoms = Counter(), Counter()
        visits, hits = 0, 0
        futures = [[(u, self.coordinate(i, u, v))
                    for u, v in self.words(i, 6, True)] for i in range(N)]
        cuts = self.cuts
        prev = (-1, -1)
        with path.open() as f:
            for line in f:
                r, idx, *band = map(int, line.split())
                assert prev < (r, idx) and 5 <= r < 19 and 0 <= idx < 2*N*N*W
                prev = (r, idx)
                assert len(band) and len(band) % 2 == 0
                seen[r] += 1
                atoms[r] += sum(b-a for a, b in zip(band[::2], band[1::2]))
                if r < 10:
                    continue
                g, k = divmod(idx, W)
                i, j = divmod(g//2, N)
                flip = g % 2
                for side, t, b, f0 in ((0, i, j, flip), (1, j, i, 0)):
                    if not futures[t]:
                        continue
                    other = self.opposite(b, f0)
                    for u, (l, h) in futures[t]:
                        visits += 1
                        if side and flip:
                            l, h = UNIT-h, UNIT-l
                        for a0, b0 in zip(band[::2], band[1::2]):
                            # Solve X+rho*Y = (1+rho)*z for the other position.
                            if side:
                                lo = min((p+Q)*a0*UNIT-p*h*D for p in cuts[k:k+2])//(Q*D)
                                hi = 1+max((p+Q)*b0*UNIT-p*l*D for p in cuts[k:k+2])//(Q*D)
                            else:
                                lo = min(((p+Q)*a0*UNIT-Q*h*D)//(p*D) for p in cuts[k:k+2])
                                hi = 1+max(((p+Q)*b0*UNIT-Q*l*D)//(p*D) for p in cuts[k:k+2])
                            a = bisect_left(other, (hi+1,))
                            if a and other[a-1][1] >= lo:
                                break
                        else:
                            continue
                        hits += 1
                        rank[-1, (), t, u] = r+1
                        cut = F(cuts[k], Q) if side else F(Q, cuts[k+1])
                        for (v0, w0), d in upper[t, b].items():
                            if d >= cut:
                                rank[v0, w0, t, u] = r+1
        assert len(stats['layers']) == 19
        for j, item in enumerate(stats['layers'], 1):
            assert item['layer'] == j and item['digits'] == min(8, j+3)
            if j >= 5:
                assert item['incomplete'] == seen[j] and item['missing'] == atoms[j]
        assert seen[19] == atoms[19] == 0
        return rank, visits, hits

    def machine(self, rules):
        nodes = [(i, (), (i,)) for i in range(34)]
        edges = []

        def allowed(word, history):
            k = len(word)
            for l in range(k-16):
                def ok(s):
                    j = history[l+s]
                    for t in (j, self.part[j]):
                        if t < 0 or not self.active[t] & (1 << word[l+s]):
                            continue
                        key = (history[l] if s else -1, word[l:l+s], t, word[l+s:l+s+6])
                        if rules[key] > k-l-s:
                            return True
                    return False
                if not any(ok(s) for s in range(7)):
                    return False
            return True

        for k, (start, word, history) in enumerate(nodes):
            i = history[-1]
            for d, j in enumerate(self.adj[i], 1):
                if j < 0:
                    continue
                if self.active[i] & (1 << d):
                    v, h = word+(d,), history+(j,)
                    if not allowed(v, h):
                        continue
                    assert len(v) <= 24
                    target = len(nodes)
                    nodes.append((start, v, h))
                else:
                    target = j
                edges.append((k, d, target))
        return nodes, edges


    def pads(self):
        assert self.adj[16][1] == 16 and not self.active[16]
        words = []
        for i in range(34):
            pending = deque([(i, '')])
            while pending:
                h, w = pending.popleft()
                if h == 16:
                    words.append(w)
                    break
                if len(w) < 4:
                    for d, j in enumerate(self.adj[h], 1):
                        if j >= 0:
                            pending.append((j, w+str(d)))
        assert len(words) == 34
        return words


def digit(d, iv):
    x, y = iv
    return A*A//(d*A+y), -(-(A*A)//(d*A+x))


def prepend(word, iv):
    for d in reversed(word):
        iv = digit(int(d), iv)
    return iv


def extrema(nodes, edges, rounds):
    def iterate(back, seed):
        values = [(0, A)]*len(nodes)
        for _ in range(rounds):
            out = [(A, 0)]*len(nodes)
            for i, d, j in edges:
                if back:
                    i, j = j, i
                if values[j][0] > values[j][1]:
                    continue
                a, b = digit(d, values[j])
                l, h = out[i]
                out[i] = min(a, l), max(b, h)
            for i, (a, b) in seed.items():
                l, h = out[i]
                out[i] = min(a, l), max(b, h)
            if out == values:
                break
            values = out
        return values

    right = iterate(False, {})
    left = iterate(True, {1: prepend('11111131231', right[32]),
                          32: prepend('13213111111', right[1])})
    top, i, j = max((3*A+left[i][1]+right[j][1], i, j) for i, d, j in edges
                    if d == 3 and left[i][0] <= left[i][1] and right[j][0] <= right[j][1])
    stop = 3*A+prepend('213111111', right[1])[1]+prepend('1', right[32])[1]
    assert stop < top
    return dict(arm=top, fixed=stop, source=i, target=j)


def verify(graph, residual, stats, low):
    c = Controller(graph, stats)
    assert stats['weighted'] == 1 and stats['atoms'] == 194286030
    upper = c.width_bounds()
    rules, visits, hits = c.landing(residual, stats, upper)
    nodes, edges = c.machine(rules)
    cap = extrema(nodes, edges, 76)
    # Two tails, each agreeing in at least 80 digits.
    assert F(cap['arm'], A)+F(2, 2**79) < low
    digest = sha256(''.join(f'{i} {d} {j}\n' for i, d, j in edges).encode()).hexdigest()
    return dict(width_records=sum(map(len, upper.values())),
                probes=visits, compatible=hits,
                states=len(nodes), edges=len(edges), graph_sha256=digest,
                max_run=max(len(w) for _, w, _ in nodes),
                rounds=76, denominator=A, height=cap, pads=c.pads())
