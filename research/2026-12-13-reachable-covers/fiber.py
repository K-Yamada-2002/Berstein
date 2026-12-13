"""Bounds on the size of the exact 4.2 fiber using successor graphs."""
from fractions import Fraction as F
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
p = runpy.run_path(str(HERE.parent / "2026-12-13-fiber-density" / "pressure.py"))
J, bounds, hits, step, legal = (p[k] for k in ("J", "bounds", "hits", "step", "legal"))
THREE = ("131", "32313", "31323")
RADIUS = 12
S = F(6, 5)


def language(inner):
    """A 3 with arms x,y. Check until decided or 12 digits in total."""
    bans = set()

    def visit(x, y):
        w = x[::-1]+"3"+y
        if not legal(w, bans):
            return
        a, b = bounds(x)
        c, d = bounds(y)
        if b+d < S:
            return
        if a+c > S or len(x)+len(y) == RADIUS:
            if inner or a+c > S:
                bans.update((w, w[::-1]))
            return
        left = b-a > d-c if inner else len(x) < len(y)
        for i in "123":
            visit(x+i, y) if left else visit(x, y+i)

    visit("", "")
    return sorted(bans)


def rivals(bans, arms):
    """For the inner language, check even those windows cut by the mark."""
    seen = 0
    fixed = {0: "3", **{-a: b for a, b in enumerate(arms[0], 1)},
             **{a: b for a, b in enumerate(arms[1], 1)}}

    def visit(j, x, y):
        nonlocal seen
        seen += 1
        w = x[::-1]+"3"+y
        mark = len(x)-j
        parts = [w]
        if j and 0 <= mark < len(w):
            parts = [w[:mark], w[mark+1:]]
        if not all(legal(q, bans) for q in parts):
            return
        a, b = bounds(x)
        c, d = bounds(y)
        if b+d < S:
            return
        assert a+c <= S and len(x)+len(y) < (2*RADIUS if j else RADIUS)
        left = b-a > d-c
        pos = j-1-len(x) if left else j+1+len(y)
        for i in fixed.get(pos, "123") if j else "123":
            visit(j, x+i, y) if left else visit(j, x, y+i)

    # Farther than RADIUS, the first RADIUS digits inspected cannot
    # see the mark. Check that this bulk tree ends by that depth.
    visit(0, "", "")
    bulk = seen
    for j in range(-RADIUS, RADIUS+1):
        if j and fixed.get(j, "3") == "3":
            visit(j, "", "")
    return dict(ordinary=bulk, near=seen-bulk)


def successors(bans, arms):
    prefixes = {w[:i] for w in bans for i in range(len(w))}

    def context(w):
        return max((a for a in prefixes if w.endswith(a)), key=len)

    t = (5, -6, 0, -5)
    for left, w in zip((True, False), arms):
        assert legal(w, bans)
        for i in w:
            t = step(t, i, left)
    assert hits(t)
    start = t
    todo = [(t, context(arms[0]), context(arms[1]))]
    index = {todo[0]: 0}
    edges = []
    for t, l, r in todo:
        a, b, c, d = t
        assert abs(a*d-b*c) == 25
        left = abs(c+2*d) < 10
        row = []
        for i in "123":
            h = (l if left else r)+i
            u = step(t, i, left)
            if not legal(h, bans) or not hits(u):
                continue
            state = (u, context(h), r) if left else (u, l, context(h))
            if state not in index:
                index[state] = len(todo)
                todo.append(state)
            row.append((index[state], left, i))
        edges.append(row)
        assert len(todo) < 15000

    def prune(ids):
        while True:
            new = {v for v in ids if any(w in ids for w, _, _ in edges[v])}
            if new == ids:
                return new
            ids = new

    alive = prune(set(range(len(todo))))
    assert 0 in alive
    returns = {v for v in alive if todo[v][0] == start}
    stats = dict(reached=len(todo), live=len(alive), forms=len({todo[v][0] for v in alive}),
                 same_form=len(returns), can_avoid=len(prune(alive-returns)))
    return [[e for e in row if e[0] in alive] for row in edges], stats


def pressure(edges, inner, power, memory):
    # Start the two denominator products afresh after the fixed arms.
    def children(state):
        k, l, r = state
        for j, left, i in edges[k]:
            u = l if left else r
            h = (u+i)[-memory:]
            child = (j, h, r) if left else (j, l, h)
            yield child, p["weight"](u, i, power, not inner)

    _, graph = p["build"]((0, "", ""), children)
    scale = p["SCALE"]
    v = [10**18]*len(graph)
    for k in range(500):
        w = [sum(c*v[j] for j, c in row) for row in graph]
        # The strict final inequalities alone certify the vector.
        gaps = [a-scale*b if inner else scale*b-a for a, b in zip(w, v)]
        if min(gaps) > 0:
            assert min(v) > 0
            return dict(power=str(power), memory=memory, vertices=len(v), steps=k,
                        strict_slack=str(min(gaps)), max_entry=str(max(v)))
        v = [(a+scale*b)//(2*scale) for a, b in zip(w, v)]
    raise AssertionError("No strict inequality within the iteration limit")


def verify():
    assert J[0] < F(1, 2) < J[1]
    assert all(J[0] <= bounds(d)[0] < bounds(d)[1] <= J[1] for d in "123")
    assert bounds("3")[1] < bounds("2")[0] < bounds("2")[1] < bounds("1")[0]
    assert 4+2*F(1, 5) > 3+S > 2+2*J[1]
    output = {}
    for case, arms, memory, tests in [
        ("three", ("11", "11"), 5, [(True, 415), (False, 416)]),
        ("inner", ("111112", "112111"), 5, [(True, 441)]),
        ("outer", ("", ""), 5, [(False, 442)]),
    ]:
        bans = THREE if case == "three" else language(case == "inner")
        assert set(bans) == {w[::-1] for w in bans}
        edges, stats = successors(bans, arms)
        result = dict(bans=bans, arms=arms, graph=stats)
        if case != "outer":
            result["guards"] = rivals(bans, arms)
        for inner, value in tests:
            result["lower" if inner else "upper"] = pressure(edges, inner, F(value, 1000), memory)
        output[case] = result
    return output


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps(verify(), indent=2))
