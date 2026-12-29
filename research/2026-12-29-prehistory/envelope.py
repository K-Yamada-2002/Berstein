"""Upper and lower witnesses for all flank lengths at the centered maximum."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cmp_to_key
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-29-window"))
import postwindow as base

P = "1323"
A = "112312131133"
B = "121122122113121123"
C = "13213111111"
Z = "1113"
EXITS = ("23", "12131133", "1333", "1322131123")
SHORT = {
    4: ("121122122123", P),
    5: ("121122122112131123121123", P),
    6: ("12112212211323", P),
    7: ("12112212211311", "1311"),
    8: ("1211221221131223", P),
    9: ("1211221221131223", P),
    10: ("121122122113121133", P),
    11: ("121122122113121122131123", P),
}
BLOCK = "211312112212211"
assert BLOCK == A[:3][::-1] + "3" + B[:11]
X, Y = (A, P), (B, P)


def left(k):
    if k is None:
        return X
    assert k >= 7
    if k < 10:
        return A[:9] + C + "13", Z
    j, v = divmod(k-10, 4)
    if v < 3:
        return A + P*j + C + "3", Z
    return A + P*j + EXITS[3], P


def right(n):
    if n is None:
        return Y
    assert n >= 4
    if n < 12:
        return SHORT[n]
    j, v = divmod(n-12, 4)
    return B + P*j + EXITS[v], P


def compare(a, b):
    """Exact sign by alternating order. Periodic parts need no arithmetic."""
    u, v = a
    w, z = b
    stop = max(len(u), len(w)) + len(v)*len(z)
    for i, (x, y) in enumerate(zip(u+v*stop, w+z*stop)):
        if i == stop:
            break
        if x != y:
            return 1 if (x < y) == (i % 2 == 0) else -1
    return 0


def bounds(a, b):
    def enclose(path):
        return base.G.q.enclosure(tuple(tuple(map(int, w)) for w in path))
    return tuple(3+x+y for x, y in zip(enclose(a), enclose(b)))


class Chart:
    def __init__(self):
        self.nodes, edges = base.graph()
        assert len(self.nodes) == 143 and len(edges) == 349
        self.step = {(i, str(d)): j for i, d, j in edges}
        assert len(self.step) == len(edges)
        active = {1, 32}
        while True:
            new = active | {j for i, _, j in edges if i in active}
            if new == active:
                break
            active = new
        assert len(active) == 133
        self.edges = [(i, str(d), j) for i, d, j in edges if i in active]
        self.g = defaultdict(list)
        for i, d, j in self.edges:
            self.g[i].append((d, j))
            self.g[~j].append((d, ~i))
        fresh = len(self.nodes)
        for i, w, j in ((1, "11111131231", 32), (32, C, 1)):
            v = ~i
            for t, d in enumerate(w):
                k = fresh if t+1 < len(w) else j
                fresh += 1
                self.g[v].append((d, k))
                v = k
        assert all(k in self.g for v in self.g for _, k in self.g[v])
        assert self.step[48, "3"] == 57 and self.nodes[8] == (8, ())
        for v, d, i in ((48, "1", 41), (41, "1", 34), (34, "2", 8)):
            assert self.g[~v] == [(d, ~i)]
        cap = base.G.extrema(self.nodes, edges, 100)
        assert F(cap["fixed"], base.G.A) < F("4.135")

    def choices(self, states):
        after = defaultdict(set)
        for v in states:
            for digit, j in self.g[v]:
                after[digit].add(j)
        return after

    def greedy(self, states, count=0):
        states = frozenset(states)
        seen = {}
        text = ""
        while (states, count % 2) not in seen:
            seen[states, count % 2] = len(text)
            after = self.choices(states)
            d = (min if count % 2 == 0 else max)(after)
            text += d
            states = frozenset(after[d])
            count += 1
        q = seen[states, count % 2]
        return text[:q], text[q:]

    def losses(self, inward):
        """Each list uses the first wrong digit or first step onto the fixed bridge."""
        v, w, shift = (~48, A, 3) if inward else (57, B, 7)
        assert compare(self.greedy([v]), (w, P)) == 0
        states = {v}
        options = []
        loop = None
        answer = []
        for i, d in enumerate(w + P):
            if i == len(w):
                loop = states
            after = self.choices(states)
            assert d == (min if i % 2 == 0 else max)(after)
            for e, dest in after.items():
                left_over = {j for j in dest if e != d or (inward and j >= 0)}
                if left_over:
                    s, p = self.greedy(left_over, i+1)
                    options.append(((w+P)[:i]+e+s, p))
            states = {j for j in after[d] if not inward or j < 0}
            assert states
            n = i + 1 - shift
            if n < (0 if inward else 4):
                continue
            if not options:
                assert inward and n < 4
                continue
            best = max(options, key=cmp_to_key(compare))
            if inward and n < 7:
                assert bounds(best, Y)[1] < F("4.3115515")
                continue
            expect = left(n) if inward else right(n)
            assert compare(best, expect) == 0 and compare(best, (w, P)) < 0
            answer.append(n)
        assert loop == states
        # The best candidate of the next block at its first step beats
        # all earlier ones, then stays available throughout that block.
        answer_fn = left if inward else right
        last = len(w)+4-shift
        assert compare(answer_fn(last), answer_fn(last+1)) < 0
        return dict(loop=len(loop), checked=answer)

    def competitors(self):
        lo, hi = bounds(X, SHORT[4])
        assert lo > F("4.3115518")
        rows = [bounds(self.greedy([~i]), self.greedy([j]))[1]
                for i, d, j in self.edges if d == "3" and (i, j) != (48, 57)]
        m = max(rows)
        assert m < F("4.311548") < lo
        return dict(others=len(rows), largest_upper=base.G.q.decimal_bound(m, 25, True))


def witnesses(chart):
    """Build actual words starting at the roots. Forbid even the 15-digit
    unconditioned block everywhere except at the indicated peak."""
    def read(v, w, peak=False):
        i, head = v
        for pos, d in enumerate(w):
            i = chart.step[i, d]
            head += d
            if head == BLOCK:
                assert peak and pos == 11
                head = head[1:]
            while not BLOCK.startswith(head):
                head = head[1:]
        return i, head

    def star(s, w):
        states = set(s)
        todo = list(states)
        for v in todo:
            t = read(v, w)
            if t not in states:
                states.add(t)
                todo.append(t)
        return states

    def image(s, w, peak=False):
        return {read(v, w, peak) for v in s}

    origin = {(32, "")}
    # The fixed connector C is the inward reading starting at state 32.
    for w in ("13", "3"):
        star(image({(1, "")}, w), Z)
    rev = P[::-1]
    periodic = star(image(origin, rev), rev)
    before = image(periodic, A[::-1])
    before |= image(origin, A[:9][::-1])
    before |= image(star(origin, rev), A[::-1])
    before |= image(star(image(periodic, EXITS[3][::-1]), rev), A[::-1])
    assert {v for v, _ in before} == {48}
    for w, p in SHORT.values():
        star(image(before, "3"+w, True), p)
    tail = star(image(before, "3"+B, True), P)
    for w in EXITS:
        star(image(tail, w), P)
    return dict(before=sorted(before), repeated_suffix=sorted(tail))


def check():
    graph = Chart()
    result = dict(competitors=graph.competitors(), inward=graph.losses(True),
                  outward=graph.losses(False), paths=witnesses(graph))
    assert base.G.q.matrix(map(int, P)) == (7, 24, 9, 31)
    for k, n in ((7, 4), (9, 4), (10, 4), (13, 9), (17, 14)):
        a = bounds(left(k), Y)
        b = bounds(X, right(n))
        assert a[1] < b[0] or b[1] < a[0]
        result[f"{k},{n}"] = base.G.q.decimal_bound(max(a[0], b[0]), 26)
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(), indent=2))
