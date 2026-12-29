"""Small exact-radius examples accompanying the countability criterion."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json


@lru_cache(None)
def enclosure(s):
    if not s:
        return Q(0), Q(1)
    a, b = enclosure(s[1:])
    d = int(s[0])
    return 1 / (d+b), 1 / (d+a)


def height(v):
    k = len(v)//2
    assert len(v) == 2*k+1
    return tuple(int(v[k])+x+y for x, y in zip(enclosure(v[:k][::-1]),
                                                enclosure(v[k+1:])))


def graph(words, allow):
    tabs = defaultdict(list)
    for v in sorted(words):
        tabs[v[:-1]].append(v)
    edges = {v: set(tabs[v[1:]]) for v in words}
    if allow is not None:
        edges = {v: {w for w in ws if v+w[-1] in allow} for v, ws in edges.items()}
    while True:
        living = set().union(*edges.values()) & {v for v in edges if edges[v]}
        if living == edges.keys():
            return edges
        edges = {v: edges[v] & living for v in living}


def components(edges):
    def reachable(e, start):
        use = {start}
        todo = [start]
        while todo:
            for w in e[todo.pop()]-use:
                todo.append(w)
                use.add(w)
        return use

    back = defaultdict(set)
    for v, adj in edges.items():
        for w in adj:
            back[w].add(v)
    lookup = {}
    cycles = {}
    for v in sorted(edges):
        if v in lookup:
            continue
        c = reachable(edges, v) & reachable(back, v)
        for w in c:
            lookup[w] = v
        if len(c) == 1 and v not in edges[v]:
            continue
        assert all(len(edges[w] & c) == 1 for w in c)
        w = v
        digits = ""
        for _ in range(len(c)):
            digits += w[len(v)//2]
            w, = edges[w] & c
        assert w == v
        word = min(digits[i:]+digits[:i] for i in range(len(c)))
        assert word not in cycles.values()
        cycles[v] = word
    return lookup, cycles


def examine(words, a, b, strict=True, allow=None):
    edges = graph(words, allow)
    lohi = {v: height(v) for v in edges}
    if not edges or max(h for l, h in lohi.values()) >= b:
        return
    marks = {v for v in edges if lohi[v][0] > a}
    if any(lohi[v][1] >= a for v in edges if v not in marks):
        return
    # These examples have simple cycles only. Distinct connectors
    # are counted separately, even when they use the same ends.
    lookup, cycles = components(edges)
    high = {lookup[v] for v in marks} & set(cycles)
    if strict and (len(high) != 1 or set(lookup[v] for v in marks) != high):
        return
    arcs = defaultdict(list)
    for v, edges_v in edges.items():
        for w in edges_v:
            if lookup[v] != lookup[w]:
                arcs[lookup[v]].append(lookup[w])
    marked = {lookup[v] for v in marks}
    connectors = []
    lists = []

    def visit(first, v, used, meet):
        meet = meet or v in marked
        if v in cycles:
            if len(used) == 1:
                connectors.append(used[0] + ">" + cycles[v])
            used = used+[cycles[v]]
            if first not in high and v not in high and meet:
                lists.append(used)
        for w in arcs[v]:
            visit(first, w, used, meet)

    for v in cycles:
        visit(v, v, [], False)
    m = max(map(len, lists), default=0)
    return dict(radius=len(next(iter(edges)))//2, vertices=len(edges),
                edges=sum(map(len, edges.values())), marks=len(marks),
                cycles=sorted(cycles.values()), high=sorted(cycles[x] for x in high),
                connectors=sorted(connectors), low_to_low_marked=len(lists),
                m=m, k=max(0, m-2))


def classical(a, b):
    # A digit >=3 is impossible. Prune factors only by a strict
    # lower bound forcing a height above b. Keep even lengths too.
    assert 2 < a < b < 3
    words = {""}
    for n in range(1, 34):
        words = {s+d for s, d in product(words, "12") if (s+d)[1:] in words}
        if n % 2:
            words = {v for v in words if height(v)[0] <= b}
            result = examine(words, a, b)
            if result:
                assert not result["connectors"] and result["m"] == 0
                return dict(a=str(a), b=str(b), **result)
    raise AssertionError((a, b))


def ideal(w):
    return min(w[i:]+w[:i] for i in range(len(w)))


def restricted(blocks, seams, high):
    # Here the finite graph itself is imposed. No test of
    # exhaustiveness for the full classical sublevel is intended.
    s = blocks[0]*32
    for connector, period in zip(seams, blocks[1:]):
        s += connector + period*32
    words = {s[i:i+49] for i in range(len(s)-48)}
    result = examine(words, Q("4.12"), Q("4.21"), False,
                     {s[i:i+50] for i in range(len(s)-49)})
    cyc = list(map(ideal, blocks))
    assert result["cycles"] == sorted(cyc)
    assert result["connectors"] == sorted(x+">"+y for x, y in zip(cyc, cyc[1:]))
    assert result["high"] == sorted(cyc[j] for j in high)
    assert result["m"] == len(cyc)
    return result


def run():
    tests = [classical(Q(a), Q(b)) for a, b in
             [("2.8", "2.9"), ("2.9", "2.98"), ("2.98", "2.997")]]
    a, b = "1121221", "112122"
    periods = [a[::-1], b, b[::-1], a]
    u, w = "2211121", "1121111"
    return dict(full=tests,
                restricted_low_three=restricted(periods[:3], ["3", ""], []),
                restricted_low_four=restricted(periods, ["3", "", "3"], []),
                restricted_high_four=restricted([u[::-1], "3"+w, w[::-1]+"3", u],
                                                ["", "323", ""], [1, 2]))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions")
    print(json.dumps(run(), indent=2))
