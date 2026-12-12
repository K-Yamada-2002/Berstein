"""Locate genuine backward cylinders in the three-ban chart at 4.2."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import os
import runpy
import tempfile

HERE = Path(__file__).resolve().parent
original = runpy.run_path(str(HERE.parent / "2026-12-13-moving-bands" / "verify.py"))
U = 2**48


def chart():
    m = json.loads(Path("graph.json").read_text())
    raw = iter(Path("graph.dat").read_text().splitlines())
    _, n, e, a, b, t, p, _ = next(raw).split()
    assert int(n) == len(m["geometry"]) == 26
    for _ in range(int(t)+int(p)+int(b)-int(a)+2):
        next(raw)
    bounds = []
    for key in m["geometry"]:
        next(raw)
        parity, l, h, _, length = map(int, next(raw).split())
        assert parity == key[1]
        bounds.append((l, h))
        for _ in range(length+int(e)):
            next(raw)
    return m, bounds


def locate():
    m, bounds = chart()
    contexts = sorted(m["live_contexts"], key=len, reverse=True)
    masks = {count: {} for count in (1, 2, 4, 8)}
    for size in range(8):
        for digits in product("123", repeat=size):
            u = "".join(digits)
            w = "22"+u
            if any(b in w for b in m["forbidden"]):
                continue
            ctx = next(s for s in contexts if w.endswith(s))
            x, y = Q(0), Q(1)
            for d in w:
                x, y = 1/(int(d)+y), 1/(int(d)+x)
            for parity in (0, 1):
                i = m["geometry"].index([ctx, parity, w[-2:]])
                l, h = bounds[i]
                for count, found in masks.items():
                    for k in range(count):
                        # The original shape interval differs from the
                        # printed endpoints by less than one unit.
                        a = l+(h-l)*k//count
                        b = l+(h-l)*(k+1)//count
                        if a+1 < U*x and U*y < b-1:
                            found.setdefault((i, k), u)
    # Conversely, after seven outward steps the shape is in one
    # of these closed cylinders even for arbitrary initial r in [0,1].
    possible = {count: set() for count in masks}
    assert max(map(len, contexts)) <= 7
    for digits in product("123", repeat=7):
        v = "".join(digits)
        if any(b in v for b in m["forbidden"]):
            continue
        ctx = next(s for s in contexts if v.endswith(s))
        x, y = Q(0), Q(1)
        for d in digits:
            x, y = 1/(int(d)+y), 1/(int(d)+x)
        for parity in (0, 1):
            i = m["geometry"].index([ctx, parity, v[-2:]])
            l, h = bounds[i]
            for count, cells in possible.items():
                for k in range(count):
                    a = l+(h-l)*k//count
                    b = l+(h-l)*(k+1)//count
                    if a <= U*y and U*x <= b:
                        cells.add((i, k))
    for count in masks:
        assert set(masks[count]) == possible[count]
    assert [len(t) for t in masks.values()] == [26, 52, 100, 182]
    return {parts: dict(found=len(table), total=26*parts,
                        max_length=max(map(len, table.values())),
                        suffixes=[[table.get((i, k)) for k in range(parts)] for i in range(26)])
            for parts, table in masks.items()}


def run():
    if not __debug__:
        raise RuntimeError("Assertions required")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        proof = original["geometry"]()
        result = locate()
        assert result[8]["max_length"] == 7
        print(json.dumps(dict(graph=proof, charts=result), indent=2))


if __name__ == "__main__":
    run()
