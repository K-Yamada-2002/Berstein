"""Reconstruct the marked 43/10 fiber and its four-digit future presentation."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import gcd
from pathlib import Path
import json
import sys


HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "2026-12-25-fiber-430"
PINS = {
    "fiber.py": "87fa567cb47993edd534410169985686bdd225ad2690986fedc26ade3dee53ea",
    "audit_guards.py": "046240aa5a011701d66e6d4e1caf4375cfb760e404ec71f4a1ee5874595ac7ae",
    "inner.bans": "8045ca456800f5e6b29b5e54c0df6fe6dcc4847fb90d3c95d0084682d0e4c4af",
    "necessary.bans": "4d46d89a08559396969d9bcca7104828933d392b12bf02b6ffd0ca08caac1471",
    "necessary.json": "cfd88df9c946d943ee16be6aea5e1d90d59fbfe093ff897259be33af7826b84e",
}
if not __debug__:
    raise SystemExit("enable assertions")
for name, digest in PINS.items():
    assert sha256((OLD / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(OLD))
import fiber
import audit_guards as audit


DIGITS = "123"
Q = F(43, 10)
CAP = F("4.29999")
OUTER = (OLD / "necessary.bans").read_text().split()
INNER = (OLD / "inner.bans").read_text().split()


def topology(adj):
    start = min(adj)
    back = {i: [] for i in adj}
    for i, row in adj.items():
        for j in row:
            back[j].append(i)

    def distances(graph):
        seen, todo = {start: 0}, [start]
        for i in todo:
            for j in graph[i]:
                if j not in seen:
                    seen[j] = seen[i]+1
                    todo.append(j)
        assert len(seen) == len(graph)
        return seen

    d = distances(adj)
    period = gcd(*(abs(d[i]+1-d[j]) for i, row in adj.items() for j in row))
    return dict(vertices=len(adj), edges=sum(map(len, adj.values())), period=period,
                out_radius=max(d.values()), in_radius=max(distances(back).values()))


def core(adj):
    # The caller checks both directions of reachability in the surviving graph.
    old = set(adj)
    steps = 0
    while True:
        new = {j for i in old for j in adj[i]}
        assert new <= old
        if new == old:
            break
        old = new
        steps += 1
    assert old
    return old, steps


def word_occurs(graph, word, side):
    # The active side is chosen at the vertex, before the digit is read.
    current = {i for i in graph if graph[i][0][1] == side}
    for char in word:
        queue, targets = list(current), set()
        for i in queue:
            for j, left, digit in graph[i]:
                if left == side:
                    if digit == char:
                        targets.add(j)
                elif j not in current:
                    queue.append(j)
                    current.add(j)
        current = targets
        if not current:
            return False
    return bool(current)


def bounds(u, v):
    assert min(len(u), len(v)) >= 8
    w, k = u[::-1]+"3"+v, len(u)
    tests = [audit.hbounds(w, i) for i in range(k-8, k+9) if w[i] == "3" and i != k]
    return max([F(2)] + [l for l, h in tests]), max([F(18, 5)] + [h for l, h in tests])


def exact():
    guard = audit.audit(OLD)
    assert guard == json.loads((OLD / "audit-guards.json").read_text())
    assert F(guard["cap"]) == CAP and F(guard["least_rival_lower"]) > Q
    rows, stats = fiber.graph(Q, OUTER, ("", ""), 9000)
    graph = {i: row for i, row in enumerate(rows) if row}
    assert all(len({s for _, s, _ in row}) == 1 for row in graph.values())
    assert len(graph) == stats["live"] == 4878 and 0 in graph
    assert not any(word_occurs(graph, w, side) for w in INNER for side in (False, True))
    forms = {0: (10, -13, 0, -10)}
    todo = [0]
    for i in todo:
        a, b, c, d = forms[i]
        assert abs(a*d-b*c) == 100
        assert len({digit for j, left, digit in graph[i]}) == len(graph[i])
        for j, left, digit in graph[i]:
            assert left == (abs(c+2*d) < 20)
            f = fiber.step(forms[i], digit, left)
            if j not in forms:
                forms[j] = f
                todo.append(j)
            assert forms[j] == f
    assert set(forms) == set(graph) and len(set(forms.values())) == stats["forms"]
    active, steps = core({i: [j for j, _, _ in row] for i, row in graph.items()})
    chart = {i: graph[i] for i in active}
    main = topology({i: [j for j, _, _ in row] for i, row in chart.items()})
    assert (len(chart), main["period"]) == (4786, 2)
    starts = [(0, "", "")]
    for _ in range(24):
        starts = [(j, u+d*left, v+d*(not left)) for i, u, v in starts
                  for j, left, d in graph[i]]
    assert len(starts) == 106 and all(i in active for i, u, v in starts)
    good, bad = [], []
    for i, u, v in starts:
        l, h = bounds(u, v)
        if h < CAP:
            good.append((i, u, v))
        else:
            assert l > Q
            bad.append(l)
    assert len(good) == 74 and len(bad) == 32
    mixed = max(bounds(u, v)[1] for i, u, _ in good for j, _, v in good)
    assert mixed < CAP
    info = dict(outer=stats, guard=guard, absence_tests=2*len(INNER),
                pruning_steps=steps, paired=main, starts=len(starts), accepted=len(good),
                denied=len(bad), denied_margin=str(min(bad)-Q),
                mixed=len(good)**2, mixed_upper=str(mixed))
    info["loop_chart"] = forms[2338]
    info["largest_entry"] = max(abs(x) for f in forms.values() for x in f)
    return chart, good, info


def synchronous(chart, starts):
    @lru_cache(None)
    def right(i):
        if chart[i][0][1]:
            return [("", i)]
        return [(d+w, k) for j, _, d in chart[i] for w, k in right(j)]

    left = {i: [(d, w, k) for j, _, d in chart[i] for w, k in right(j)]
            for i in sorted(chart) if chart[i][0][1]}
    edges = {i: [j for d, w, j in row] for i, row in left.items()}
    sync = topology(edges)
    assert (len(left), sync["period"]) == (2430, 1)
    sizes = Counter(len(w) for i in left for d, w, k in left[i])
    assert max(sizes) == 3
    entries = [(k, u, v+w) for i, u, v in starts for w, k in right(i)]
    assert len(set(entries)) == len(entries)

    def runs(which):
        old = set(chart)
        for k in range(1, 100):
            old = {j for i in old for j, s, _ in chart[i] if s == which}
            if not old:
                return k-1
        raise AssertionError("too many consecutive digits")

    maxrun = [runs(True), runs(False)]
    prev = {i: {""} for i in left}
    counts = []
    for m in range(1, 5):
        bank = {}
        for i, row in left.items():
            for d, r, j in row:
                for w in prev[j]:
                    bank.setdefault((i, d+w), set()).add((r, j))
        counts.append(sum(len(k)-1 for k in bank.values()))
        prev = {i: set() for i in left}
        for i, w in bank:
            prev[i].add(w)
    assert counts == [897, 290, 27, 0]
    rules = {a: next(iter(b)) for a, b in bank.items()}
    adj = {(i, w): [(j, w[1:]+d) for d in DIGITS if (j, w[1:]+d) in rules]
           for (i, w), (r, j) in rules.items()}
    dec = topology(adj)
    assert dec["period"] == 1 and len(adj) == 10696
    ambient = F("0.26"), F("0.80")
    assert ambient[0] < audit.J[0] < audit.J[1] < ambient[1]
    one = [audit.hull(d, ambient) for d in "321"]
    assert ambient[0] < one[0][0] and one[-1][1] < ambient[1]
    assert all(x[1] < y[0] for x, y in zip(one, one[1:]))
    for w in map("".join, product(DIGITS, repeat=4)):
        a, b = audit.hull(w, ambient)
        l, h = audit.hull(w[:3], ambient)
        assert ambient[0] < a < b < ambient[1] and l < a < b < h
    info = dict(entries=len(entries), max_run=maxrun, synchronous=sync,
                outputs=dict(sorted(sizes.items())), collisions=counts, decorated=dec)
    return left, entries, rules, adj, info


def minimize(left):
    # A deterministic presentation of all left futures in this component.
    states, index = [], {}

    def insert(choices):
        s = tuple(sorted(set(choices)))
        if not s:
            return -1
        if s not in index:
            index[s] = len(states)
            states.append(s)
        return index[s]

    for i in sorted(left):
        insert([i])
    rows = []
    for group in states:
        rows.append(tuple(insert(j for i in group for d, w, j in left[i] if d == k)
                          for k in DIGITS))
    labels = [0]*len(rows)
    rounds = 0
    while True:
        rounds += 1
        patterns, new = {}, []
        for row in rows:
            nxt = tuple(labels[j] if j >= 0 else -1 for j in row)
            new.append(patterns.setdefault(nxt, len(patterns)))
        if new == labels:
            break
        labels = new
    small = list(patterns)
    main, steps = core({i: [j for j in row if j >= 0] for i, row in enumerate(small)})
    renumber = {i: n for n, i in enumerate(sorted(main))}
    T = [tuple(renumber[j] if j >= 0 else -1 for j in small[i]) for i in sorted(main)]
    summary = topology({i: [j for j in row if j >= 0] for i, row in enumerate(T)})
    assert (len(states), len(small), len(T)) == (3071, 587, 434)
    info = dict(states=len(states), largest=max(map(len, states)), minimized=len(small),
                rounds=rounds, pruning=steps, recurrent=summary)
    return T, info


def check_loops(rules, adj):
    origin = (2338, "2111")
    words = ["211111212", "211121212"]
    loops = []
    for w in words:
        i, r = origin, ""
        z = w + i[1]
        for k in range(len(w)):
            assert i[1] == z[k:k+4]
            s, j = rules[i]
            r += s
            step = (j, z[k+1:k+5])
            assert step in adj[i]
            i = step
        assert i == origin and "3" not in w+r
        loops.append((w, r))
    diffs = []
    for pair in zip(*loops):
        for reverse in (False, True):
            intervals = sorted(audit.hull(w[::-1] if reverse else w,
                               (F("0.26"), F("0.80"))) for w in pair)
            diffs.append(intervals[1][0]-intervals[0][1])
    assert min(diffs) > 0
    return dict(origin=origin, loops=loops, gaps=list(map(str, diffs)))


def main():
    c, g, info = exact()
    l, e, rules, adj, data = synchronous(c, g)
    _, counts = minimize(l)
    assert data["max_run"] == [3, 3]
    result = dict(exact=info, sync=data, subset=counts, binary=check_loops(rules, adj))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
