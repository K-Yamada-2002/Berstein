"""Verify the one-digit expanding map on the paired graph for height 41/10."""
from collections import Counter, deque
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
trace = runpy.run_path(str(HERE.parent / "trace/check.py"))
jump = trace["jump"]
cf = trace["cf"]
H = trace["HINGE"]
J = F(2637, 10000), F(3957, 5000)


def topology(g, root):
    def bfs(adj):
        d = {root: 0}
        queue = deque([root])
        while queue:
            i = queue.popleft()
            for k in adj[i]:
                if k not in d:
                    d[k] = d[i]+1
                    queue.append(k)
        assert d.keys() == g.keys()
        return d
    reverse = {j: [] for j in g}
    for i in g:
        for j in g[i]:
            reverse[j].append(i)
    d = bfs(g)
    rev = bfs(reverse)
    period = gcd(*(abs(d[i]+1-d[j]) for i in g for j in g[i]))
    return dict(states=len(d), edges=sum(map(len, g.values())),
                forward=max(d.values()), backward=max(rev.values()), period=period)


def image(w, domain=J):
    a, b, c, d = cf(w)
    return tuple(sorted((a*x+b)/(c*x+d) for x in domain))


def check():
    f, rules, chart, g, _ = jump["chart_data"]()
    resets = trace["check"]()
    assert H == 94 and len(g) == 875
    for i in g:
        assert g[i] and len({left for j, digit, left in g[i]}) == 1
        assert len({digit for j, digit, left in g[i]}) == len(g[i])
    old = topology({i: [j for j, d, left in g[i]] for i in g}, H)
    read = {i for i in g if g[i][0][2]}
    assert H in read

    def until_left(i, w=""):
        if i in read:
            yield w, i
        else:
            assert len(w) < 2
            for j, digit, left in g[i]:
                assert not left
                yield from until_left(j, w + digit)

    edges = {i: [(d, w, k) for j, d, _ in g[i] for w, k in until_left(j)]
             for i in read}
    short = topology({i: [k for d, w, k in edges[i]] for i in read}, H)
    assert short["period"] == 1

    def words(i, n):
        if not n:
            yield ""
        else:
            for d, w, k in edges[i]:
                for v in words(k, n-1):
                    yield d + v

    counts = []
    for n in range(1, 4):
        label = {(i, d+v, w, k) for i in read for d, w, k in edges[i]
                 for v in words(k, n-1)}
        counts.append(len(label) - len({(i, u) for i, u, w, k in label}))
    assert counts == [70, 6, 0]
    rules = {(i, u): (w, k) for i, u, w, k in label}
    A = {}
    for i, u in rules:
        w, j = rules[i, u]
        A[i, u] = [(j, u[1:]+d) for d in "123" if (j, u[1:]+d) in rules]
        assert A[i, u]
    new = topology(A, (H, "122"))
    assert new["states"] == 956 and new["period"] == 1
    # The three- and two-step cylinders have the asserted order and nesting.
    for i in read:
        a = sorted((image(v), v) for v in set(words(i, 3)))
        assert all(t[0][1] < s[0][0] for t, s in zip(a, a[1:]))
        for (l, h), v in a:
            assert J[0] < l < h < J[1]
            m, M = image(v[:2])
            assert m < l and h < M
    assert all(J[0] < image(k)[0] < image(k)[1] < J[1] for k in "123")
    s, t = trace["EVEN"]
    for a, b in (s, t):
        assert a[:3] == "122"
        assert trace["follow"](g, H, a, b) == H
        assert len(a) % 2 == 0
    bounds = [image(a[::-1]) for a in (s[0], t[0])]
    assert bounds[0][1] < bounds[1][0] or bounds[1][1] < bounds[0][0]
    # The separated tails used to hit short windows.
    assert all(0 < (9 - 4*y)/(8*y + 7) < 1 for y in J)
    split = [image(a*3, (F(0), F(1))) for a in (s[0], t[0])]
    assert split[0][1] < split[1][0] or split[1][1] < split[0][0]
    return dict(graph=old, left=short, collisions=counts, markov=new,
                forward_intervals=[list(map(str, p)) for p in split],
                right_length=dict(sorted(Counter(len(w) for w, j in rules.values()).items())),
                binary_loops=[s, t], reverse_intervals=[list(map(str, p)) for p in bounds],
                entry=resets["entrance"])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(), indent=2))
