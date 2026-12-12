"""Reproduce the optional searches. Acceptance uses returns.py only."""
from bisect import bisect_right
from math import log, sqrt
from pathlib import Path
import runpy
import sys

from returns import HERE, P, UNIT, WINDOWS, paired

matrix, pull, legal = (paired[k] for k in ("matrix", "pull", "legal"))
fiber = runpy.run_path(str(HERE.parent/"2026-12-13-fiber-density"/"pressure.py"))
A = "1112"
GROWTH = (5+2*sqrt(6))**2
CYCLE = log(GROWTH)
ALPHA = (2*sqrt(6)-3)/5
BETA = (2*sqrt(6)-3)/3
DEN = 2+BETA-(P/UNIT)*(1+BETA)


def words(n):
    root = (3, -4, -4, -3)

    def visit(x, y, form):
        if form == root and legal("11"+x+"2111") and legal("11"+y+A):
            if pull(matrix(x), paired["J"], matrix(y)) == paired["J"]:
                yield x, y
        if len(x)+len(y) >= n:
            return
        left = abs(form[2]+2*form[3]) < 10
        for digit in "123":
            if not legal("11"+(x if left else y)+digit):
                continue
            step = fiber["step"](form, digit, left)
            if fiber["hits"](step):
                yield from visit(x+digit if left else x, y if left else y+digit, step)

    yield from visit("", "", root)


def angle_and_gain(w):
    a, b, c, d = matrix(w)
    c, d = a+2*c, b+2*d
    angle = ((d-2*c)/(d-c)-P/UNIT)*UNIT
    return angle, ((BETA*c+d)/DEN)**2


def seeds():
    by_word = {}
    for x, y in words(40):
        while (not x.endswith("2111") or not y.endswith(A) or
               abs(angle_and_gain(y)[0]) >= WINDOWS[11][2]-3):
            x += "2111"
            y += A
        by_word.setdefault(y, x)
    return sorted((angle_and_gain(y)[1], x, y) for y, x in by_word.items())


def circular_menu(pool):
    low, high, _ = WINDOWS[11]
    span = log(high/low)-1e-11
    arcs = sorted((log(k) % CYCLE, k, x, y) for k, x, y in pool)
    n = len(arcs)
    arcs += [(v+CYCLE, k, x, y) for v, k, x, y in arcs]
    ends = [arc[0] for arc in arcs]
    # Furthest reachable start after one interval.
    jump = [bisect_right(ends, v+span)-1 for v in ends]
    best = []
    for i in range(n):
        j = i
        for count in range(1, 40):
            if jump[j] == j:
                break
            j = jump[j]
            if j >= n+i:
                if not best or count < len(best):
                    best = []
                    j = i
                    for _ in range(count):
                        best.append(arcs[j])
                        j = jump[j]
                break
        if len(best) == 34:
            break
    return best


def direct(pool, count):
    # Binary search a cutoff on gain, then unwrap the chosen circular order.
    lo, hi = 0, len(pool)
    while lo < hi:
        m = (lo+hi)//2
        trial = circular_menu(pool[:m+1])
        if trial and len(trial) <= count:
            hi = m
        else:
            lo = m+1
    menu = circular_menu(pool[:lo+1])
    ratio = WINDOWS[11][1]/WINDOWS[11][0]
    options = sorted((k*GROWTH**i, x+"2111"*i, y+A*i)
                     for _, k, x, y in menu for i in range(13))
    chain = []
    for k, x, y in options:
        if not chain or chain[-1][0]*ratio < k:
            chain = []
        while len(chain) > 1 and chain[-2][0]*ratio >= k:
            chain.pop()
        chain.append((k, x, y))
        if k*ratio >= GROWTH*chain[0][0]:
            assert len(chain) == count
            return "".join(x+" "+y+"\n" for _, x, y in chain)
    raise RuntimeError("No direct cover found")


def layers():
    pool = [(x, y, matrix(y)) for x, y in words(24)]
    after = ALPHA-6.6e-12, ALPHA+6.6e-12
    output = []
    for count, w in ((200, 2.6e-5), (200, 3.1e-5), (480, 0)):
        inp = (ALPHA-w, ALPHA+w) if w else (0.5, 0.5)
        menu = set()
        for x, y, (a, b, c, d) in pool:
            low, high = ((r*a+c)/(r*b+d) for r in inp)
            l, h = sorted(((r*(a*BETA+b)+c*BETA+d)/(r*BETA+1))**2 for r in inp)
            k = 0
            while k == 0 or low < after[0] or high > after[1]:
                low = (3+2*low)/(8+5*low)
                high = (3+2*high)/(8+5*high)
                k += 1
            menu.add((log(h)+k*CYCLE, log(l)+k*CYCLE, x+"2111"*k, y+A*k))
        output.append("layer %d\n" % count)
        output.extend(x+" "+y+"\n" for _, _, x, y in sorted(menu)[:count])
        after = inp
    return "".join(output)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    path = Path(sys.argv[1])
    path.mkdir(exist_ok=True)
    pool = seeds()
    print(len(pool), "candidate returns")
    for size in (34, 35):
        (path/f"{size}.txt").write_text(direct(pool, size))
    (path/"layers.txt").write_text(layers())
