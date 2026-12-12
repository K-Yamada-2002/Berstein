"""Comparison of all ternary paths at 21/5, including transient vertices."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
fiber = runpy.run_path(str(HERE.parent/"2026-12-13-reachable-covers"/"fiber.py"))
ROOT = (5, -6, 0, -5)


def graph():
    vertices = [ROOT]
    edges = []
    for t in vertices:
        a, b, c, d = t
        assert abs(a*d-b*c) == 25 and abs(b)+abs(d) <= 20
        assert max(map(abs, t)) <= 15
        left = abs(c+2*d) < 10
        row = []
        for digit in "123":
            child = fiber["step"](t, digit, left)
            if fiber["hits"](child):
                if child not in vertices:
                    vertices.append(child)
                row.append((vertices.index(child), digit if left else ""))
        edges.append(row)
        assert len(vertices) <= 64

    # Exactly one dead end, with no additional pruning.
    ids = {v: i for i, v in enumerate(v for v, row in enumerate(edges) if row)}
    kept = [[(ids[j], w) for j, w in edges[i] if j in ids] for i in ids]
    assert len(vertices) == 64 and len(ids) == 63 and ids[0] == 0 and all(kept)
    return dict(reached=len(vertices), live=len(ids), edges=sum(map(len, kept)))


# a+b sqrt(6) is represented by (a,b).
def mul(x, y):
    a, b = x
    c, d = y
    return a*c+6*b*d, a*d+b*c


def nonnegative(a, b):
    if b >= 0:
        return a >= 0 or 6*b*b >= a*a
    return a >= 0 and a*a >= 6*b*b


@cache
def power(n):
    if n == 0:
        return (1, 0)
    return mul((5, 2), power(n-1))


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert fiber["J"] == (Q(5, 19), Q(19, 24))
    assert all(fiber["J"][0] <= fiber["bounds"](d)[0] <
               fiber["bounds"](d)[1] <= fiber["J"][1] for d in "123")
    report = graph()

    # Recheck the pressure tests and strict guard used for graph sizes.
    old = fiber["verify"]()
    saved = json.loads((HERE.parent/"2026-12-13-reachable-covers"/"fiber.json").read_text())
    assert json.loads(json.dumps(old)) == saved
    assert old["outer"]["arms"] == ("", "")
    assert old["inner"]["arms"] == ("111112", "112111")
    assert Q(old["inner"]["lower"]["power"]) == Q(441, 1000)
    assert Q(old["outer"]["upper"]["power"]) == Q(442, 1000)
    return dict(comparisons=report, lower=old["inner"]["lower"],
                upper=old["outer"]["upper"], guards=old["inner"]["guards"])


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
