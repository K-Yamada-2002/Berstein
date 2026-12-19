"""Rational data for a chart using the ratio of physical hull widths."""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-19-kf-obstructions"))
from language import Language, cf_matrix, cf_outer
sys.path.pop(0)

UNIT = 1 << 40


def lower(x):
    return x.numerator * UNIT // x.denominator


def upper(x):
    return -lower(-x)


def digits(w):
    return tuple(map(int, w))


def quotient(lg):
    """Identify only labels with identical continuation languages."""
    labels = {p: 0 for p in lg.states}
    while True:
        index, new = {}, {}
        for p in lg.states:
            step = tuple(labels.get(lg.step(p, d), -1) for d in (1, 2, 3))
            new[p] = index.setdefault(step, len(index))
        if labels == new:
            break
        labels = new
    # Check the congruence independently of how the partition was obtained.
    rows = {}
    for p, k in labels.items():
        row = tuple(labels.get(lg.step(p, d), -1) for d in (1, 2, 3))
        assert rows.setdefault(k, row) == row
    return labels


def shape_image(interval, digit):
    a, b = interval
    x, y = digit * UNIT + a, digit * UNIT + b
    return UNIT**2 // y, -(-UNIT**2 // x)


def ratio_cuts(width, parts, scale):
    # Any strictly increasing list of positive integers ending at UNIT
    # defines a chart. No transcendental comparison enters the proof.
    with localcontext() as ctx:
        ctx.prec = 50
        pitch = Decimal(scale) / (width * parts)
        cuts = [int(round(UNIT * (j * pitch).exp()))
                for j in range(-width * parts, 1)]
    assert 0 < cuts[0] and cuts[-1] == UNIT
    assert all(a < b for a, b in zip(cuts, cuts[1:]))
    return cuts


@dataclass
class Chart:
    bans: tuple[str, ...]
    width: int
    grid: int
    scale: str
    memory: int = 2
    split: tuple[str, ...] = ()
    group: str = ""

    def __post_init__(self):
        self.lg = lg = Language([1, 2, 3], [digits(b) for b in self.bans])
        self.labels = quotient(lg)
        assert self.memory >= 1
        self.extend = {digits(w) for w in self.split}
        # If a longer suffix is needed after a transition, all its
        # shorter prefixes and suffixes must already be remembered.
        for w in self.extend:
            assert len(w) >= self.memory
            if len(w)>self.memory:
                assert w[1:] in self.extend and w[:-1] in self.extend
        # Include every reachable pair of context and remembered suffix.
        todo = deque([()])
        seen = set()
        representatives = {}
        while todo:
            w = todo.popleft()
            key = self.key(w)
            if key is None or key in seen:
                continue
            seen.add(key)
            if len(w) >= self.memory:
                representatives[key] = w
            for d in lg.digits:
                todo.append(w + (d,))

        def children(k):
            return [self.key(representatives[k] + (d,)) for d in lg.digits]

        live = set(representatives)
        while True:
            nxt = {k for a in live for k in children(a) if k is not None}
            assert nxt <= live
            if nxt == live:
                break
            live = nxt
        states = sorted(live)
        self.n = len(states)
        self.index = {k: i for i, k in enumerate(states)}
        self.reps = [representatives[k] for k in states]
        self.edges = [tuple(-1 if t is None else self.index[t] for t in children(k))
                      for k in states]
        self.shapes = self.shape_intervals()
        self.ends = []
        for w in self.reps:
            p = lg.scan(w)
            lo, hi = [cf_outer(lg.extremal_tail(p, low).digits(70)) for low in (True, False)]
            assert F(1, 4) <= lo[0] < lo[1] < hi[0] < hi[1] <= F(4, 5)
            self.ends.append((lower(lo[0]), upper(lo[1]), lower(hi[0]), upper(hi[1])))

        self.partial = [-1] * self.n
        if self.group:
            if self.group == "23+12":
                self.partial = self.add_partial_states("23")
                self.second = self.add_partial_states("12")
                self.partial.extend([-1]*(len(self.edges)-len(self.partial)))
            else:
                self.partial = self.add_partial_states(self.group)
            self.n = len(self.edges)

    def add_partial_states(self, group):
        """One restriction per ordinary state, landing in a separate terminal layer."""
        assert group in ("12", "23")
        partial = [-1]*len(self.edges)
        first, last = digits(group)
        lookup = {}
        for i in range(self.n):
            edges = self.edges[i]
            if min(edges) < 0:
                continue
            row = tuple(t if first <= d <= last else -1 for d,t in enumerate(edges,1))
            key = row, self.reps[i][-1]
            lo, hi = self.shapes[i]
            if key not in lookup:
                lookup[key] = len(self.edges)
                self.edges.append(row)
                self.shapes.append((lo,hi))
                # Each digit reverses order, with disjoint digit intervals.
                low = shape_image(self.ends[row[last-1]][2:], last)
                high = shape_image(self.ends[row[first-1]][:2], first)
                assert low[1] < high[0]
                self.ends.append(low + high)
                partial.append(-1)
            j = lookup[key]
            a,b = self.shapes[j]
            self.shapes[j] = min(a,lo),max(b,hi)
            partial[i] = j
        for i,j in enumerate(partial):
            if j < 0:
                continue
            assert i < self.n <= j and partial[j] == -1
            assert self.shapes[j][0] <= self.shapes[i][0] < self.shapes[i][1] <= self.shapes[j][1]
            for a,b in zip(self.edges[i],self.edges[j]):
                assert b == -1 or a == b
        # In particular, a merged shape hull must fit every successor.
        for i in range(self.n,len(self.edges)):
            for d,t in enumerate(self.edges[i],1):
                if t >= 0:
                    lo,hi = shape_image(self.shapes[i],d)
                    assert self.shapes[t][0] <= lo < hi <= self.shapes[t][1]
        return partial

    def key(self, w):
        p = self.lg.scan(w)
        if p is not None:
            j = self.memory
            while j < len(w) and w[-j:] in self.extend:
                j += 1
            return self.labels[p], w[-j:]

    def shape_intervals(self):
        boxes = [(0, UNIT)] * self.n
        for _ in range(20):
            new = [(UNIT, 0)] * self.n
            for a, row in zip(boxes, self.edges):
                for d, i in enumerate(row, 1):
                    if i >= 0:
                        l, h = shape_image(a, d)
                        new[i] = min(new[i][0], l), max(new[i][1], h)
            boxes = new
        for a, row in zip(boxes, self.edges):
            assert 0 <= a[0] < a[1] <= UNIT
            for d, i in enumerate(row, 1):
                if i >= 0:
                    l, h = shape_image(a, d)
                    assert boxes[i][0] <= l < h <= boxes[i][1]
        return boxes

    def write(self, path, parts):
        cuts = ratio_cuts(self.width, parts, self.scale)
        with open(path, "w") as f:
            print(self.n, self.width, self.grid, parts, UNIT, file=f)
            for t, r, e in zip(self.edges, self.shapes, self.ends):
                print(*t, *r, *e, file=f)
            print(*cuts, file=f)
            if self.group:
                print(*self.partial, file=f)
                if self.group == "23+12":
                    print(*self.second, file=f)
