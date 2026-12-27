"""Height bound without ranks. Check all states, including the marked roots."""
from collections import defaultdict, deque
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json

from plan import HERE, PINS, RULES
from active import A, extrema

# Import the old chart generator and the elementary Q(sqrt(10)) arithmetic.
spec = spec_from_file_location('quadratic', HERE.parent / '2026-12-25-unranked-four-guard/check.py')
q = module_from_spec(spec)
spec.loader.exec_module(q)


def machine(adj, rules):
    # A vertex remembers the ordinary state and all not-yet-finished
    # forbidden strings that started at an *earlier* digit.
    opens = defaultdict(set)
    for states, before, core, endings in rules:
        for i in states:
            for after in endings.split(','):
                opens[i].add(before + core + after)
    nodes = [(i, ()) for i in range(34)]
    number = {x: i for i, x in enumerate(nodes)}
    edges = []
    for v, (i, pending) in enumerate(nodes):
        for d, j in enumerate(adj[i], 1):
            if j < 0:
                continue
            new = {u[1:] for u in opens[i].union(pending) if u[0] == str(d)}
            if '' in new:
                continue
            dest = (j, tuple(sorted(new)))
            if dest not in number:
                number[dest] = len(nodes)
                nodes.append(dest)
            edges.append((v, d, number[dest]))
    return nodes, edges


def padding(nodes, edges):
    assert nodes[16] == (16, ()) and (16, 2, 16) in edges
    prev = defaultdict(list)
    for i, d, j in edges:
        prev[j].append((d, i))
    pad = {16: ''}
    todo = deque([16])
    while todo:
        k = todo.popleft()
        for d, i in prev[k]:
            if i not in pad:
                pad[i] = str(d) + pad[k]
                todo.append(i)
    assert len(pad) == len(nodes)
    return [pad[i] for i in range(len(nodes))]


def in_sqrt10(a, b):
    return q.add((F(3), F(0)), q.add(q.exact10(a), q.exact10(b)))


def sharp(nodes, edges, value=in_sqrt10):
    # Nonnegative vertices read away from the marker. Negative ones
    # (-1-i) read inwards, and on reaching one of the roots may cross
    # the fixed block back into the outward graph.
    graph = defaultdict(list)
    for i, d, j in edges:
        graph[i].append((d, j))
        graph[~j].append((d, ~i))
    fresh = len(nodes)
    for i, word, j in [(1, '11111131231', 32), (32, '13213111111', 1)]:
        h = ~i
        for p, d in enumerate(word):
            k = j if p == len(word)-1 else fresh
            graph[h].append((int(d), k))
            h = k
            fresh += 1
    live = set(graph)
    while True:
        new = {i for i in live if any(j in live for d, j in graph[i])}
        if new == live:
            break
        live = new

    def largest(v):
        s = frozenset([v])
        assert v in live
        seen, text = {}, []
        odd = False
        while (s, odd) not in seen:
            seen[s, odd] = len(text)
            choices = [(d, j) for i in s for d, j in graph[i] if j in live]
            d0 = (max if odd else min)(d for d, _ in choices)
            s = frozenset(j for d, j in choices if d == d0)
            text.append(d0)
            odd = not odd
        n = seen[s, odd]
        return text[:n], text[n:]

    # Use rational enclosing intervals to separate all strictly smaller
    # contenders. Resolve the remaining comparisons as exact sums of quadratic irrationals.
    candidates = []
    for i, d, j in edges:
        if d != 3 or ~i not in live or j not in live:
            continue
        l, r = largest(~i), largest(j)
        a, b = q.enclosure(l)
        x, y = q.enclosure(r)
        candidates.append((3+a+x, 3+b+y, i, j, l, r))
    lo, hi, _, _, l, r = max(candidates)

    val = value(l, r)
    ties = []
    for low, high, i, j, a, b in candidates:
        if high >= lo:
            assert value(a, b) == val
            ties.append([i, j])
    assert ties
    return (lo, hi), dict(candidates=len(candidates), ties=ties,
                          left=[''.join(map(str, u)) for u in l],
                          right=[''.join(map(str, u)) for u in r],
                          exact=[str(v) for v in val],
                          lower=q.decimal_bound(lo, 65),
                          upper=q.decimal_bound(hi, 65, True))


def guard(rules=RULES, value=in_sqrt10):
    adj = q.chart_data()
    assert q.CHART_SHA == PINS['chart']
    nodes, edges = machine(adj, rules)
    pads = padding(nodes, edges)
    cap = extrema(nodes, edges, 100)
    (lo, hi), details = sharp(nodes, edges, value)
    assert F(cap['fixed'], A) < lo <= hi <= F(cap['arm'], A)
    assert 4 < lo and hi < F('4.312')
    graph = ''.join(f'{i} {d} {j}\n' for i, d, j in edges).encode()
    return dict(states=len(nodes), edges=len(edges), graph_sha256=sha256(graph).hexdigest(),
                pads=pads, rounds=100, denominator=A, bounds=cap, **details)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print(json.dumps(guard(), indent=2))
