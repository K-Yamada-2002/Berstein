"""Small strict loop certificates, independent of the entropy extraction."""
from collections import deque
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json


# Ternary invariant hull, including for the marked seam
J = F(1, 4), F(4, 5)
CORNERS = list(product(J, repeat=2))


def canonical(coeff):
    s = 1 if next(x for x in coeff if x) > 0 else -1
    return tuple(s*x for x in coeff)


@lru_cache(None)
def point(coeff):
    a, b, c, d = coeff
    val = [a*x*y + b*x + c*y + d for x, y in CORNERS]
    if 0 in val:
        return CORNERS[val.index(0)]
    for i, j in ((0, 1), (1, 3), (3, 2), (2, 0)):
        if val[i]*val[j] < 0:
            t = val[i]/(val[i]-val[j])
            x, y = tuple(p+t*(q-p) for p, q in zip(CORNERS[i], CORNERS[j]))
            assert a*x*y + b*x + c*y + d == 0
            return x, y
    return None


def make(q, letters):
    p, n = (q-3).as_integer_ratio()
    root = canonical((0, n, n, -p)), '3', '3'
    states, rows = [root], {}
    entrance = {root: ('', '')}
    for state in states:
        coeff, u, v = state
        a, b, c, d = coeff
        assert abs(a*d-b*c) == n*n
        x, _ = point(coeff)
        left = abs(a*x+c) < n
        edges = rows[state] = []
        for char in letters:
            k = int(char)
            t = canonical((c, d, a+k*c, b+k*d) if left else (b, a+k*b, d, c+k*d))
            if point(t) is None:
                continue
            e = (char, '') if left else ('', char)
            g, h = add((u, v), e)
            if '131' in g or '131' in h:
                continue
            child = t, g[-2:], h[-2:]
            if child not in entrance:
                entrance[child] = add(entrance[state], e)
                states.append(child)
            edges.append((e, child))
    return rows, entrance


def add(first, second):
    return tuple(a+b for a, b in zip(first, second))


def continuant(w):
    c, d = 0, 1
    for k in w:
        c, d = d, c+int(k)*d
    return d


def certify(q, letters):
    assert letters in ('12', '123')
    # Every 3 outside the marked 3 has an arm starting with 2 or 3.
    noncentral = 2+2*J[1]
    if '3' in letters:
        noncentral = max(noncentral, 3+J[1]+1/(2+J[0]))
    assert noncentral < q
    graph, entrance = make(q, letters)
    back = {v: [] for v in graph}
    for v, edges in graph.items():
        for e, w in edges:
            back[w].append((e, v))
    best = None
    for v, edges in graph.items():
        if len(edges) < 2:
            continue
        returns = {v: ('', '')}
        todo = deque([v])
        while todo:
            u = todo.popleft()
            for e, w in back[u]:
                if w not in returns:
                    returns[w] = add(e, returns[u])
                    todo.append(w)
        loops = [add(e, returns[w]) for e, w in edges if w in returns]
        for a, b in product(loops, repeat=2):
            pair = add(a, b), add(b, a)
            if a >= b:
                continue
            for words in zip(*pair):
                assert words[0] != words[1] and len(words[0]) == len(words[1]) > 0
            cost = max(continuant(w) for p in pair for w in p)
            trial = cost, entrance[v], pair, v
            if best is None or trial < best:
                best = trial
    assert best is not None
    cost, start, loops, v = best
    power = (4*cost*cost).bit_length()
    assert 4*cost*cost < 2**power
    return dict(q=str(q), states=len(graph), noncentral_upper=str(noncentral),
                entrance=start, vertex=v, loops=loops, max_Q=cost,
                strict_dimension_lower=f"1/{power}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps([certify(F('4.1'), '12'), certify(F('4.3'), '123')], indent=2))
