"""Exact size of a covering grid for the marked-height equations at 4.2."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
import json
import os
import runpy
import tempfile

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "2026-12-13-successor-ranges"
access = runpy.run_path(str(PREVIOUS / "access.py"))
U = 2**48
P = Q(509, 500)
WIDTH = 155


@dataclass
class Axis:
    lower: Q
    upper: Q
    width: Q
    step: Q

    @property
    def span(self):
        return self.upper-self.lower

    @property
    def middle(self):
        return (self.lower+self.upper)/2


def axes():
    """Use outward bounds for extrema and a lower bound for one shape step."""
    meta, bounds = access["chart"]()
    raw = iter(Path("graph.dat").read_text().splitlines())
    _, n, e, a, b, t, p, _ = next(raw).split()
    assert (int(n), int(a), int(b)) == (26, -WIDTH, WIDTH)
    for _ in range(int(t)+int(p)+int(b)-int(a)+2):
        next(raw)
    out = []
    for i, key in enumerate(meta["geometry"]):
        _, upper_width = map(int, next(raw).split())
        parity, l, h, anchor, length = map(int, next(raw).split())
        assert (l, h) == bounds[i] and key[1] == parity
        tails = [tuple(Q(int(v), U) for v in next(raw).split()) for _ in range(length)]
        for _ in range(int(e)):
            next(raw)
        lo, hi = tails[anchor]
        assert 0 < l < h < U and 0 < lo < hi < 1
        # r/(1+r*a) increases with r and decreases with a.
        low = Q(l)/(U+l*hi)
        high = Q(h)/(U+h*lo)
        if parity:
            low, high = -high, -low
        # Removing up to one unit at a printed outer endpoint leaves
        # at least the following length in shape coordinates.
        step = Q((h-l)//8-1, U)/(1+Q(h, U)*hi)**2
        assert 0 < step < high-low and 0 < upper_width <= U
        out.append(Axis(low, high, Q(upper_width, U), step))
    return out


def charts(sides):
    # Each ordered pair has a fixed first coefficient. Overlay the
    # original pitch on the new ratio. Split only the other coefficient.
    grid = {k: P**k for k in range(-WIDTH-10, WIDTH+11)}
    for i, x in enumerate(sides):
        for j, y in enumerate(sides):
            err = (x.span*x.width+y.span*y.width)/2
            assert 0 < err < Q(1, 20)
            lo = grid[-WIDTH]
            hi = min(grid[WIDTH], y.span/x.span)
            if hi < lo:
                continue
            low = lo/(1+err)**2
            high = hi/(1-err)**2
            assert grid[-WIDTH-10] < low < high < grid[WIDTH+10]
            for k in range(-WIDTH-10, WIDTH+10):
                if grid[k+1] < low or grid[k] > high:
                    continue
                shift = min(hi/(1-err), grid[k+1]*(1+err))*x.span/2
                a, b = y.lower-shift, y.upper+shift
                assert -1 < x.middle < 1 and -1 < a < b < 1
                count = ceil((b-a)/y.step)
                assert (b-a)/count <= y.step
                yield i, j, k, a, b, count


def tally(sides):
    sizes = Counter()
    ks = Counter()
    for i, j, k, a, b, count in charts(sides):
        sizes[count] += 1
        ks[k] += count
    return dict(slots=sum(ks.values()), ratio_range=[min(ks), max(ks)+1],
                pair_bins=sum(sizes.values()), bins_by_slice_count=sorted(sizes.items()))


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        report = access["original"]["geometry"]()
        data = access["locate"]()
        old = json.loads((PREVIOUS/"access.json").read_text())
        assert report == old["graph"] and data[8] == old["charts"]["8"]
        sides = axes()
        stats = tally(sides)
        stats.update(graph=report, old_slots=data[8]["found"]**2*WIDTH,
                     max_distortion=str(max(x.width*x.span for x in sides)))
        print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    run()
