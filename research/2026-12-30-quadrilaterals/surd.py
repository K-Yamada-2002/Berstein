#!/usr/bin/env python3
"""Separate exact replay of the products and initial splitting inequalities."""

from functools import lru_cache
from pathlib import Path


class S:
    # (p + q sqrt(2))/d
    def __init__(self, p, q=0, d=1):
        assert d
        k = 1 if d > 0 else -1
        self.p, self.q, self.d = k*p, k*q, k*d

    def __add__(self, z):
        return S(self.p*z.d+self.d*z.p, self.q*z.d+self.d*z.q, self.d*z.d)

    def __sub__(self, z):
        return S(self.p*z.d-self.d*z.p, self.q*z.d-self.d*z.q, self.d*z.d)

    def __mul__(self, z):
        return S(self.p*z.p+2*self.q*z.q, self.p*z.q+self.q*z.p, self.d*z.d)

    def inv(self):
        return S(self.p*self.d, -self.q*self.d, self.p**2-2*self.q**2)

    def positive(self):
        if self.p >= 0 and self.q >= 0:
            return bool(self.p or self.q)
        if self.p <= 0 and self.q <= 0:
            return False
        diff = self.p**2-2*self.q**2
        assert diff
        return (diff > 0) == (self.p > 0)

    def __lt__(self, z):
        return (z-self).positive()


low, high = S(-1, 1, 2), S(-2, 2)


def pieces(d):
    return (low, (S(d+1)+low).inv(), (S(d)+high).inv(), (S(d)+low).inv())


def split():
    for inv in (False, True):
        prev = S(100)
        for d in (1, 2, 3):
            ends = pieces(d)
            if inv:
                ends = [S(0)-x.inv() for x in ends]
            l, g, r = [y-x for x, y in zip(ends, ends[1:])]
            assert g.positive() and not prev < g
            assert g < l and g < r and r < S(4)*g
            if d == 3:
                assert l < S(4)*g
            if d == 1:
                assert S(5)*g < S(2)*l and S(3)*g < S(2)*r
            prev = g


@lru_cache(None)
def arm(n, i, code):
    # First character is the integer shift plus one. Last is the split
    # index. Interior characters form the word in reading order.
    j, *word, d = map(int, code)
    assert 1 <= d <= 3 and all(1 <= z <= 4 for z in word)
    side = int(2*i >= n)
    k = j-1+side
    assert 0 <= k <= 2
    if k == 0:
        assert word and word[0] <= (3, 1)[side]
    a, b, c, e = 1, 0, 0, 1
    for z in word:
        a, b, c, e = b, a+b*z, e, c+e*z
    v = n*(j-1)+i
    assert a*n+v*c >= 0 and b*n+v*e >= 0

    def project(z):
        return (S(a)*z+S(b))*(S(c)*z+S(e)).inv()

    x, g, h, y = sorted(map(project, pieces(d)))
    assert x < g < h < y
    l, r = S(v, 0, n), S(v+1, 0, n)
    assert (x+l).positive()
    return x+r, y+l, (h+l)*(g+l).inv(), (y+r)*(x+r).inv()


def verify():
    split()
    covered = set()
    rows = moves = 0
    for line in Path(__file__).with_name("boxes.txt").read_text().splitlines():
        p, q, r, *labels = line.split()
        n, i, j = int(p), int(q), int(r)
        assert 2 <= n <= 64 and n % 2 == 0 and 64 % n == 0 and 0 <= j <= i < n
        w = 64//n
        for x in range(i*w, (i+1)*w):
            for y in range(j*w, (j+1)*w):
                covered.update(((x, y), (y, x)))
        z = S(3, 0, 4)
        for label in labels:
            a, b = label.split('/')
            l, u, g, h = arm(n, i, a)
            p0, v, t, s = arm(n, j, b)
            assert g < s and t < h
            assert l*p0 < z < u*v
            z = u*v
            moves += 1
        assert S(4) < z
        rows += 1
    assert len(covered) == 64**2
    print(rows, moves, len(covered))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    verify()
