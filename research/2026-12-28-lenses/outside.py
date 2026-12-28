"""Physical changes of both arms. Relies on the existing revisable table."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "2026-12-28-rewrite"))
from entry import Return, background, BASE, competitors, intervals, valid
from thirds import hull


def bounds(x, y):
    a, b = hull(x)
    c, d = hull(y)
    return 3+a+c, 3+b+d


def check(table, x, y, u, v, band, low, high):
    # Left and right are physical limbs throughout. Only the table address swaps.
    assert all(valid(table, w) for w in (x, y, u, v, x[:-2], y[:-2]))
    assert (x[:-2], y[:-2]) == (u[:-1], v[:-1])
    assert x < u and y > v
    l, h = F(low), F(high)
    assert F(36*1495, 53**2) < l*l and l < h
    a, b = bounds(x, y)
    assert h < a or b < l
    words = ["".join(w) for w in product("123", repeat=2)]
    count = 0
    for prefix, other in [(x, y[:-2]), (x[:-2], y)]:
        for p, q in product(words, repeat=2):
            c, d = bounds(prefix+p, other+q)
            assert d < l or c > h
            count += 1
    assert count == 162
    assert any(a < l < h < b and (i, s, t) == band
               for a, b, i, s, t in intervals(table, v, u))
    cost, sites = competitors(table, u[:-1], v[:-1])
    assert cost < BASE
    print(x, y, "below" if h < a else "above", low, high,
          "changes to", u, v, "row", band[0], count, "exclusions",
          len(sites), "guards", sites.count(0), "periodic cases")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    assert background() == "6 sqrt(1495)/53"
    t = Return()
    assert t.memory == 1
    check(t, "12313", "12221", "1232", "1221", (1721, 5, 112),
          "4.400958", "4.401049")
    check(t, "12213", "12231", "1222", "1221", (1729, 2, 112),
          "4.411992", "4.412023")
