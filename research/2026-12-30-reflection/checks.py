"""Short endings at all single-parity maxima and a rational left-endpoint test."""
from pathlib import Path
import sys
from math import isqrt

if not __debug__:
    raise SystemExit("run with assertions")
HERE = Path(__file__).resolve().parent
PA = HERE.parent / "2026-12-28-parity"
sys.path.insert(0, str(PA))
from arithmetic import D, EPS, DIGITS, PAD, REST, obstruct, improve, heights, hull, past, reverse

TIED = {"11113113", "11131131", "113113"}
UP = {
    "111231213223313211133132": (6, "33132111231331112312"),
    "11311132": (0, "2313231323132313231"),
    "11311231": (0, "2313231323132313231"),
    "122132333132": (2, "331321231112231223122"),
    "12233132": (3, "2132213221322132213221"),
    "13313231": (1, "2132312132312132312132"),
    "2132213223": (0, "3313331333133313331"),
    "21323133": (0, "331323123313231233132"),
    "2231223123": (1, "1132311132311132311132"),
}
# Lower bounds on a from an entrance increasing the even heights.
FLOORS = {
    "11311132": 4229509640050,
    "11311231": 4229508876320,
    "2132213223": 4120131621325,
    "2231223123": 4120130795959,
}
SCALE = 10**12


def bound(w, s, upper):
    # At older positions use the oscillation after 22 unchanged digits.
    assert len(w) >= 40 and s
    z = w+s+(PAD if upper else "")
    return max([REST if upper else 0] +
               [3*D+hull(z[:j][::-1])[upper]+hull(z[j+1:])[upper]
                for j, a in enumerate(w+s) if a == "3" and j >= 18])


def starts(p, sign):
    for i, d in enumerate(p):
        for e in improve(d, (i+sign) % 2):
            yield i, past(p, i), e


def direct(p):
    """Cut straight to all 2s with all individual heights strictly below m(p)."""
    g, a, b = heights(p)
    assert a < b and len(p) <= 34
    low = isqrt(g*D*D)//a
    assert low > 4*D
    for i, d in enumerate(p):
        if "2" not in improve(d, 1-i%2):
            continue
        w = p*3+p[:i]
        z = w+"2"*32
        hi = max([4*D]+[3*D+hull(z[:j][::-1])[1]+hull(z[j+1:])[1]
                         for j in range(len(w)-len(p), len(w)) if w[j]=="3"])
        if hi < low:
            return i, hi, low
    raise AssertionError(p)


def check_floor(p, floor):
    # The actual past read towards the center must follow some branch.
    stack = list(starts(reverse(p), 0))
    count = 0
    while stack:
        i, w, s = stack.pop()
        count += 1
        if SCALE*bound(w, s, 0) > D*floor:
            continue
        assert len(s) < 24
        stack.extend((i, w, s+d) for d in DIGITS)
    return count


def floor_cap(n):
    return SCALE*n//D


def ceil_cap(n):
    return -((-SCALE*n)//D)


def run():
    rows = (PA/"periods.txt").read_text().splitlines()
    table = {p: (int(a), int(b)) for p, a, b in map(str.split, rows)}
    assert len(table) == len(rows) == 334
    assert REST < 41*D//10 and 0 < EPS <= D//10000
    delta = {}
    print("all-2 endings: period phase upper/D reverse-phase upper/D lower-peak/D")
    for p, (l, h) in sorted(table.items()):
        g, a, b = heights(p)
        assert a <= b and (a == b) == (p in TIED)
        delta[p] = g
        if p in TIED:
            assert p[::-1] in p*2
            continue
        i, u, low = direct(p)
        j, v, other = direct(reverse(p))
        assert other == low and max(u, v) < low
        print(p, i, u, j, v, low)

    pairs = 0
    for p, (l, h) in table.items():
        for q, (u, v) in table.items():
            d = delta[p]*delta[q]
            if max(l,u) <= min(h,v) and isqrt(d)**2 == d:
                assert q in (p, reverse(p))
                pairs += 1
    assert pairs == 390
    keep = {p for p in table if not obstruct(delta[p])}
    assert len(keep) == 18 and {p for p in keep if p[::-1] not in p*2} == set(UP)
    print("rational test: period lower upper nodes")
    survivors = []
    for p, (i, s) in sorted(UP.items()):
        assert s[0] in improve(p[i], i%2)
        g, a, b = heights(p)
        l, h = table[p]
        cap = bound(past(p, i), s, 1)
        hi = ceil_cap(min(h, cap))
        nodes = check_floor(p, FLOORS[p]) if p in FLOORS else 0
        lo = max(floor_cap(max(l, isqrt(g*D*D)//a+EPS)), FLOORS.get(p, 0))
        print(p, lo, hi, nodes)
        assert lo != hi
        if lo < hi:
            survivors.append(p)
    assert survivors == ["11311231", "122132333132", "12233132",
                         "13313231", "21323133", "2231223123"]


if __name__ == "__main__":
    run()
