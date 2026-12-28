"""Second reconstruction with bilinear coefficients and suffix strings.

Consumes only data files for graph and guards. Also compares the deterministic
language produced here with the one on which the polynomial test is made.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "2026-12-25-fiber-430"
A = "123"
J = F(5, 19), F(19, 24)
W = F(1, 4), F(4, 5)
Q, H = F(43, 10), F(429999, 100000)
OUTER, INNER = (set((OLD / (k+".bans")).read_text().split()) for k in ("necessary", "inner"))
if not __debug__:
    raise SystemExit("enable assertions")


@lru_cache(None)
def tails(w, I):
    a, b = I
    for d in reversed(w):
        a, b = 1/(int(d)+b), 1/(int(d)+a)
    return a, b


def intervals(u, v, I):
    x, y = tails(u, I), tails(v, I)
    return 3+x[0]+y[0], 3+x[1]+y[1]


def guards():
    for banned in (OUTER, INNER):
        assert banned == {b[::-1] for b in banned}
    for w in OUTER:
        assert any(intervals(w[:i][::-1], w[i+1:], W)[0] > Q
                   for i, k in enumerate(w) if k == "3")
    counts = []
    layer = [("", "")]
    for _ in range(9):
        new = []
        for u, v in layer:
            w = u[::-1]+"3"+v
            if not any(b in w for b in INNER) and intervals(u, v, J)[1] >= H:
                new.extend((u+a, v+b) for a, b in product(A, repeat=2))
        counts.append(len(new))
        layer = new
    assert not layer
    return counts


def contexts(bans):
    p = {b[:k] for b in bans for k in range(len(b))}
    rows = {}
    for u in sorted(p):
        row = {}
        for d in A:
            w = u+d
            if not any(w.endswith(b) for b in bans):
                row[d] = max((s for s in p if w.endswith(s)), key=len)
        rows[u] = row
    return rows


def bilinear():
    # f(x,y) = Axy + Bx + Cy + D. Discard only by the four-corner test.
    step = contexts(OUTER)
    root = ((0, 10, 10, -13), "", "")
    queue, seen, graph = [root], {root}, {}
    for s in queue:
        (a, b, c, d), l, r = s
        assert abs(a*d-b*c) == 100
        left = -20 < a+2*c < 20
        row = graph[s] = []
        for digit, v in step[l if left else r].items():
            k = int(digit)
            coeff = ((c, d, a+k*c, b+k*d) if left else (b, a+k*b, d, c+k*d))
            if min(coeff, tuple(-x for x in coeff)) != coeff:
                coeff = tuple(-x for x in coeff)
            i, j, m, n = coeff
            vals = [i*x*y+j*x*v0+m*u*y+n*u*v0
                    for x, u in ((5, 19), (19, 24)) for y, v0 in ((5, 19), (19, 24))]
            if min(vals) <= 0 <= max(vals):
                dest = (coeff, v, r) if left else (coeff, l, v)
                row.append((dest, digit if left else "", "" if left else digit))
                if dest not in seen:
                    seen.add(dest)
                    queue.append(dest)
                    assert len(seen) < 9000
    assert len(seen) == 6413
    while not all(graph.values()):
        live = {k for k in graph if graph[k]}
        graph = {k: [t for t in graph[k] if t[0] in live] for k in live}
    assert len(graph) == 4878 and root in graph
    return root, graph


def accepted(root, graph):
    # Reach the inner-ban automaton simultaneously on both arms.
    rule = contexts(INNER)
    seen = {(root, "", "")}
    todo = list(seen)
    for s, u, v in todo:
        for j, a, b in graph[s]:
            state = j, rule[u][a] if a else u, rule[v][b] if b else v
            if state not in seen:
                seen.add(state)
                todo.append(state)
    entries = [(root, "", "")]
    for depth in range(24):
        entries = [(j, u+a, v+b) for s, u, v in entries for j, a, b in graph[s]]
    assert len(entries) == 106

    def central(u, v):
        assert min(len(u), len(v)) >= 10
        w = u[::-1]+"3"+v
        for offset in range(1, 9):
            for k in (len(u)-offset, len(u)+offset):
                if w[k] == "3":
                    yield intervals(w[:k][::-1], w[k+1:], J)

    good = []
    for s, u, v in entries:
        if all(hi < H for lo, hi in central(u, v)):
            good.append((s, u, v))
        else:
            assert any(lo > Q for lo, hi in central(u, v))
    assert len(good) == 74
    high = max(hi for _, u, _ in good for _, _, v in good for lo, hi in central(u, v))
    assert high < H
    return good, dict(inner_product=len(seen), accepted=len(good), mixed=str(high))


def collapse(graph, good):
    # Work on the reachable graph beyond the good entries only. Check
    # lookahead by enumerating the admissible four-edge paths individually.
    @lru_cache(None)
    def skip(i, n):
        assert n <= 3
        if graph[i][0][1]:
            return {(i, "")}
        return {(k, b+c) for j, a, b in graph[i] for k, c in skip(j, n+1)}

    seen = {k for i, _, _ in good for k, _ in skip(i, 0)}
    todo, left = list(seen), {}
    for i in todo:
        row = left[i] = [(k, d, w) for j, d, _ in graph[i] for k, w in skip(j, 0)]
        for k, d, w in row:
            assert len(d) == 1
            if k not in seen:
                seen.add(k)
                todo.append(k)
    assert len(seen) == 2430
    order = {}
    for i in seen:
        for u in left[i]:
            for v in left[u[0]]:
                for w in left[v[0]]:
                    for z in left[w[0]]:
                        key = i, u[1]+v[1]+w[1]+z[1]
                        assert order.setdefault(key, u) == u
    assert len(order) == 10696
    return left, order


def compare(raw, left, order):
    from chart import exact, minimize, synchronous
    c, g, _ = exact()
    l, _, rules, adj, _ = synchronous(c, g)
    T, _ = minimize(l)
    # Compare the two presentations via paired traversal from a single
    # entrance. This pins the source index and label of the binary loops.
    u, v = g[0][1:]
    root = ((0, 10, 10, -13), "", "")
    state = root
    while u or v:
        state, a, b = next(t for t in raw[state] if u.startswith(t[1]) and v.startswith(t[2]))
        u, v = u[len(a):], v[len(b):]
    labels = {g[0][0]: state}
    todo = list(labels)
    for i in todo:
        e = {(a, b): j for j, a, b in raw[labels[i]]}
        assert len(e) == len(c[i]) == len(raw[labels[i]])
        for j, flag, digit in c[i]:
            dest = e[(digit, "") if flag else ("", digit)]
            if j not in labels:
                labels[j] = dest
                todo.append(j)
            assert labels[j] == dest
    assert len(set(labels.values())) == len(labels) == len(c)
    for (i, word), (w, j) in rules.items():
        assert order[labels[i], word] == (labels[j], word[0], w)
        assert {k for k in adj[i, word]} == {
            (j, word[1:]+d) for d in A if (labels[j], word[1:]+d) in order}
    # Independently start at ALL left vertices as possible first states.
    start = frozenset(left)
    queue, index, rows = [start], {start: 0}, []
    for U in queue:
        targets = []
        for d in A:
            V = frozenset(k for i in U for k, digit, _ in left[i] if digit == d)
            if V and V not in index:
                index[V] = len(queue)
                queue.append(V)
            targets.append(index.get(V, -1))
        rows.append(tuple(targets))
        assert len(queue) < 12000
    # Compare start language with the union of all polynomial states.
    pair = (0, frozenset(range(len(T))))
    todo, seen = [pair], {pair}
    for i, choices in todo:
        for d, j in enumerate(rows[i]):
            nxt = frozenset(T[k][d] for k in choices if T[k][d] >= 0)
            assert bool(nxt) == (j >= 0)
            if nxt and (j, nxt) not in seen:
                seen.add((j, nxt))
                todo.append((j, nxt))
    return dict(reached=len(labels), all_left_states=len(rows), comparison=len(seen))


if __name__ == "__main__":
    layers = guards()
    origin, raw = bilinear()
    good, result = accepted(origin, raw)
    left, order = collapse(raw, good)
    result.update(layers=layers, **compare(raw, left, order))
    print(json.dumps(result, indent=2))
