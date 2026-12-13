"""A quarter-bin obstruction for the fixed mask only, based on #66 unsplit.py."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import struct


def check():
    g, k, piece, atom = 14, -87, 3, 2
    tokens = iter(Path("graph.dat").read_text().split())

    def integer():
        return int(next(tokens))

    def interval():
        return F(integer(), 2**48), F(integer(), 2**48)

    assert next(tokens) == "FREIMAN_DYADIC_GRAPH_V1"
    n, ext, first, width, atoms, count, _ = [integer() for _ in range(7)]
    assert (n, first, width, atoms) == (106, -155, 155, 64)
    assert [interval() for _ in range(64)] == [(F(j, 64), F(j+1, 64)) for j in range(64)]
    pairs = [(integer(), integer(), integer()) for _ in range(count)]
    for _ in range(2*width+2):
        interval()

    def axis(index):
        interval()
        sign = (-1)**integer()
        l, h = interval()
        r = l if index == 0 else h
        anchor = integer()
        tails = [interval() for _ in range(integer())]

        def coordinate(j):
            if j == anchor:
                return F(0), F(0)
            a, b = tails[anchor]
            x, y = tails[j]
            values = [sign*z*(1+r*u)/(1+r*v)
                      for z, u, v in product((x-b, y-a), (a,b), (x,y))]
            return min(values), max(values)

        steps = []
        for _ in range(ext):
            state = integer()
            if state < 0:
                steps.append(None)
                continue
            spine, tag, derivative = integer(), integer(), interval()
            interval()
            interval()
            p, q = integer(), integer()
            if index in (0, g):
                steps.append((state, spine, tag, derivative, coordinate(p), coordinate(q)))
        return steps

    axes = [axis(j) for j in range(g+1)]
    left, right = axes[0], axes[g]
    mask = Path("rows").read_bytes()

    def row(i, j, k):
        if k >= 0:
            i, j, k = j, i, -1-k
        return struct.unpack_from("<Q", mask, 8*((i*n+j)*width+width+k))[0]

    assert row(0, g, k) & (1 << atom)
    pitch = F(509, 500)
    powers = [pitch**(4*d) for d in range(-2*width, 2*width+1)]
    ratio = F('0.214662')
    assert pitch**(4*k+piece) < ratio**4 < pitch**(4*k+piece+1)

    def bound(x, y, j, end):
        start = x[4][end]+ratio*y[4][end]
        stop = x[5][end]+ratio*y[5][end]
        return ((64-j)*start+j*stop)/64

    lo, hi = F("0.020582"), F("0.020589")
    assert bound(left[0], right[0], atom, 1) < lo < hi < bound(left[0], right[0], atom+1, 0)
    runs = 0
    for u, v, spine in pairs:
        x, y = left[u], right[v]
        if not x or not y or (spine and (not x[1] or not y[1])):
            continue
        a = b = k
        if not x[2] or x[2] != y[2]:
            a += bisect_right(powers, pitch**piece*(y[3][0]/x[3][1])**4) - 2*width - 1
            b += bisect_left(powers, pitch**(piece+1)*(y[3][1]/x[3][0])**4) - 2*width - 1
        if not -width <= a <= b < width:
            continue
        bits = (1 << 64)-1
        for i in range(a, b+1):
            bits &= row(x[0], y[0], i)
        while bits:
            start = (bits & -bits).bit_length()-1
            ends = (~bits) >> start
            stop = start + (ends & -ends).bit_length()-1
            bits = (bits >> stop) << stop
            assert bound(x, y, stop, 1) < lo or bound(x, y, start, 0) > hi
            runs += 1
    assert runs == 5777
    return dict(geometry=g, bin=k, quarter=piece, atom=atom, common_runs=runs,
                ratio=str(ratio), missed_normalized_interval=[str(lo), str(hi)])
