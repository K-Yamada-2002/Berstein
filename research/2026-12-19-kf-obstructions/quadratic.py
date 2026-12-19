"""Exact arithmetic for the 131 language and the ternary thickness bound.

All order decisions reduce to rational signs and squaring. Decimal conversion
is for reporting only. This module is independent of previous certificates.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import total_ordering, lru_cache
from math import isqrt


@total_ordering
@dataclass(frozen=True)
class Quad:
    radicand = 10
    a: Q = Q(0)
    b: Q = Q(0)

    def __post_init__(self):
        object.__setattr__(self, "a", Q(self.a))
        object.__setattr__(self, "b", Q(self.b))

    @classmethod
    def cast(cls, x):
        if isinstance(x, Quad) and type(x) is not cls:
            raise TypeError("mixed quadratic fields")
        return x if type(x) is cls else cls(x)

    def __add__(self, other):
        x = self.cast(other)
        return type(self)(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return type(self)(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        x = self.cast(other)
        return type(self)(self.a*x.a + self.radicand*self.b*x.b, self.a*x.b + self.b*x.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        x = self.cast(other)
        norm = x.a*x.a - self.radicand*x.b*x.b
        if not norm:
            raise ZeroDivisionError
        return self * type(self)(x.a/norm, -x.b/norm)

    def __rtruediv__(self, other):
        return self.cast(other) / self

    def __pow__(self, n):
        if n < 0:
            return (1/self)**(-n)
        out = type(self)(1)
        while n:
            if n & 1:
                out *= self
            self *= self
            n //= 2
        return out

    def sign(self):
        a, b = self.a, self.b
        if not b:
            return (a > 0) - (a < 0)
        if not a:
            return (b > 0) - (b < 0)
        if (a > 0) == (b > 0):
            return 1 if a > 0 else -1
        v = a*a - self.radicand*b*b
        return ((v > 0) - (v < 0)) * (1 if a > 0 else -1)

    def __eq__(self, other):
        try:
            x = self.cast(other)
        except (ValueError, TypeError):
            return False
        return self.a == x.a and self.b == x.b

    def __lt__(self, other):
        return (self-self.cast(other)).sign() < 0

    def __float__(self):
        return float(self.a) + float(self.b)*self.radicand**0.5

    def data(self):
        return [str(self.a), str(self.b)]

    def enclosure(self, digits=60):
        scale = 10**digits
        n = isqrt(self.radicand*scale*scale)
        bounds = self.b*Q(n, scale), self.b*Q(n+1, scale)
        return self.a+min(bounds), self.a+max(bounds)


class Ternary(Quad):
    radicand = 21


@lru_cache(None)
def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for digit in word:
        a, b, c, d = b, a+digit*b, d, c+digit*d
    return a, b, c, d


def cf(word, tail):
    a, b, c, d = matrix(tuple(word))
    return (a*tail+b)/(c*tail+d)


@lru_cache(None)
def periodic(word):
    a, b, c, d = matrix(tuple(word))
    if not c:
        raise ValueError("An empty period is not a continued fraction")
    discriminant = (d-a)**2 + 4*c*b
    factor = isqrt(discriminant//10)
    if 10*factor*factor != discriminant:
        raise ValueError("Extremum is outside Q(sqrt(10))")
    return Quad(Q(a-d, 2*c), Q(factor, 2*c))


def tail_endpoint(language, state, minimize):
    tail = language.extremal_tail(state, minimize)
    return cf(tail.prefix, periodic(tail.period))


def endpoint(language, word, minimize):
    word = tuple(word)
    state = language.scan(word)
    if state is None:
        raise ValueError("Empty cylinder")
    return cf(word, tail_endpoint(language, state, minimize == (len(word)%2 == 0)))


def hull(language, word):
    return endpoint(language, word, True), endpoint(language, word, False)


def sum_hull(language, left, right):
    a, b = hull(language, left)
    c, d = hull(language, right)
    return a+c, b+d


def merge(intervals):
    out = []
    for lo, hi in sorted(intervals):
        if lo > hi:
            raise ValueError("Reversed interval")
        if out and lo <= out[-1][1]:
            out[-1] = out[-1][0], max(hi, out[-1][1])
        else:
            out.append((lo, hi))
    return out
