"""Least restrictive flank conditions at a rational target or a rational drop."""
import argparse
from fractions import Fraction as F
from functools import cache
import json

from envelope import X, Y, left, right, base
from direct import word


def sign(x):
    return (x > 0)-(x < 0)


def quadratic(q, a):
    if q*a >= 0:
        return sign(q) or sign(a)
    return sign(q)*sign(q*q-10*a*a)


def positive(q, a, b):
    u = quadratic(q, a)
    if u*sign(b) >= 0:
        return (u or sign(b)) > 0
    return u*quadratic(q*q+10*a*a-165*b*b, 2*q*a) > 0


@cache
def term(path):
    digits = tuple(tuple(map(int, s)) for s in path)
    field = 10 if path[1] == "1323" else 165
    q, a = base.D.g.arm(digits, field)
    return (q, a, F(0)) if field == 10 else (q, F(0), a)


def height(x, y):
    return tuple(a+b+c for a, b, c in zip((3, 0, 0), term(x), term(y)))


def compare(x, y, target):
    return positive(*(u-v for u, v in zip(height(x, y), target)))


def minimum(good, start):
    k = start
    while not good(k):
        k += 1
    return k


def pick(target):
    if not compare(X, Y, target):
        return []
    if compare(X, right(4), target):
        raise ValueError("unattainable by these guards")
    i = minimum(lambda z: compare(left(z), Y, target), 7)
    j = minimum(lambda z: compare(X, right(z), target), 5)
    if compare(left(i), right(j), target):
        return [(i-1, j-1)]
    u = minimum(lambda z: compare(left(z), right(j), target), i+1)
    v = minimum(lambda z: compare(left(i), right(z), target), j+1)
    assert not compare(left(u-1), right(v-1), target)
    return [(i-1, v-1), (u-1, j-1)]


def details(target):
    guards = pick(target)
    corners = [(a[0], b[1]) for a, b in
               zip(guards+[(None, None)], [(None, None)]+guards)]
    for k, n in guards:
        assert compare(left(k+1), right(n+1), target)
    for k, n in corners:
        if k is None or k >= 7:
            assert not compare(left(k), right(n), target)
    return dict(target=list(map(str, target)),
                exclude=[dict(k=k, n=n, digits=word(k, n)) for k, n in guards])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drop", action="store_true", help="specify rational drops from b")
    parser.add_argument("targets", nargs="+", type=F)
    args = parser.parse_args()
    q, r, s = height(X, Y)
    assert (q, r, s) == base.VALUE
    print(json.dumps([details((q-v, r, s) if args.drop else (v, F(0), F(0)))
                      for v in args.targets], indent=2))
