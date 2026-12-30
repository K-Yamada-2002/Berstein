#!/usr/bin/env python3
"""Products of two shifted four-digit sets, all shifts, [3/4,4]."""

from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt

# All numbers in endpoint pairs are in units 1 / D.
D = 10**14
N = isqrt(2*D**2)
assert N*N < 2*D**2 < (N+1)**2
M0 = ((N-D)//2, (N+1-D+1)//2)
M1 = (4*M0[0], 4*M0[1])


def digit(d, a):
    l, r = a
    return D**2//(d*D+r), -(-D**2//(d*D+l))


def word(w, x):
    for d in w[::-1]:
        x = digit(d, x)
    return x


def bound_zero(w):
    # Lower bound on the prefix image of [0, infinity].
    if not w:
        return 0
    return min(word(w, (0, 0))[0], word(w[:-1], (0, 0))[0])


@lru_cache(None)
def raw():
    rows = []
    for j in range(-1, 3):
        for size in range(3):
            for w in product((1, 2, 3, 4), repeat=size):
                for d in (1, 2, 3):
                    ends = [word(w, M0), word(w, digit(d, M0))]
                    gap = [word(w, digit(d, M1)), word(w, digit(d+1, M0))]
                    (xl, xh), (yl, yh) = sorted(ends)
                    (gl, gh), (hl, hh) = sorted(gap)
                    assert xh < gl <= gh < hl <= hh < yl
                    rows.append((j, w, bound_zero(w), xl, xh, yl, yh, gl, hh))
    return rows


@lru_cache(None)
def intervals(n, i):
    # One closed phase bin [u,v]. Choose the sign of the centered
    # phase according to the half containing this whole bin.
    assert n >= 2 and D % n == 0 and n % 2 == 0 and 0 <= i < n
    u, v = i*(D//n), (i+1)*(D//n)
    upper = int(2*i >= n)
    out = []
    for j, w, pole, xl, xh, yl, yh, gl, hh in raw():
        k = j + upper
        if not 0 <= k <= 2:
            continue
        if k == 0 and (not w or w[0] > (1 if upper else 3)):
            continue
        a, b = j*D+u, j*D+v
        if a+pole < 0 or a+xl <= 0:
            continue
        x, y = b+xh, a+yl
        if x >= y:
            continue
        # Upper bound on gap ratio, lower bound on hull ratio.
        out.append((x, y, a+hh, a+gl, b+yl, b+xh))
    return sorted(out)


def spans(n, i, j):
    a, b = intervals(n, i), intervals(n, j)
    at = 3*D**2//4
    for count in range(1, 20):
        reach = at
        for x, y, g, h, p, q in a:
            for u, v, r, s, z, t in b:
                if x*u >= at:
                    break
                if g*t < h*z and r*q < s*p:
                    reach = max(reach, y*v)
        if reach > 4*D**2:
            return count
        if reach <= at:
            return 0
        at = reach
    return 0


def cover(n, i, j):
    assert 0 <= j <= i < n
    m = spans(n, i, j)
    if m:
        leaves[n] += 1
        lengths[m] += 1
        return
    assert n < 256, (n, i, j)
    for a, b in product((0, 1), repeat=2):
        if 2*j+b <= 2*i+a:
            cover(2*n, 2*i+a, 2*j+b)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    leaves, lengths = Counter(), Counter()
    for i, j in ((0, 0), (1, 0), (1, 1)):
        cover(2, i, j)
    print('leaves', sorted(leaves.items()))
    print('lengths', sorted(lengths.items()))
    print('rectangles and moves', sum(leaves.values()), sum(i*j for i, j in lengths.items()))
