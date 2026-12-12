"""One adopted atom fails the unsplit, common-child-band rule on this mask."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import struct


def check():
    tokens = iter(Path("g.dat").read_text().split())

    def integer():
        return int(next(tokens))

    def interval():
        return F(integer(), 2**48), F(integer(), 2**48)

    assert next(tokens) == "FREIMAN_DYADIC_GRAPH_V1"
    n, ext, first, width, atoms, count, _ = [integer() for _ in range(7)]
    assert (n, first, width, atoms) == (56, -155, 155, 64)
    assert [interval() for _ in range(64)] == [(F(j, 64), F(j+1, 64)) for j in range(64)]
    pairs = [(integer(), integer(), integer()) for _ in range(count)]
    for _ in range(2*width+2):
        interval()

    # Both sides have state zero. Sample the middle of its shape box.
    interval()
    sign, r, anchor = (-1)**integer(), sum(interval())/2, integer()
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
        steps.append((state, spine, tag, derivative, coordinate(integer()), coordinate(integer())))

    mask = Path("rows").read_bytes()

    def row(i, j, k):
        if k >= 0:
            i, j, k = j, i, -1-k
        return struct.unpack_from("<Q", mask, 8*((i*n+j)*width+width+k))[0]

    k = -102
    assert row(0, 0, k) & (1 << 28)
    pitch = F(509, 500)
    powers = [pitch**d for d in range(-2*width, 2*width+1)]
    ratio = pitch**k * F(1000001, 1000000)
    assert pitch**k < ratio < pitch**(k+1)

    def bound(x, y, j, end):
        left = x[4][end] + ratio*y[4][end]
        right = x[5][end] + ratio*y[5][end]
        return ((64-j)*left + j*right)/64

    lo, hi = F("0.209907"), F("0.209909")
    assert bound(steps[0], steps[0], 28, 1) < lo < hi < bound(steps[0], steps[0], 29, 0)
    runs = 0
    for u, v, spine in pairs:
        x, y = steps[u], steps[v]
        if not x or not y or (spine and (not x[1] or not y[1])):
            continue
        a = b = k
        if not x[2] or x[2] != y[2]:
            a += bisect_right(powers, y[3][0]/x[3][1]) - 2*width - 1
            b += bisect_left(powers, y[3][1]/x[3][0]) - 2*width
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
    assert runs == 5719
    return dict(geometry=0, bin=k, atom=28, common_runs=runs,
                missed_normalized_interval=[str(lo), str(hi)])
