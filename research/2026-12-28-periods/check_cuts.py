#!/usr/bin/env python3
"""Small exact checks of the cut signs and the cyclic trace factor.

Use counting measure on the blocks. Test exponent 1, t=41/10, alphabet
bound 4, and a factor 3/2 at each occurrence of 12. The combinatorial
identities do not require a pressure zero or a large block length.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
import json


@cache
def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for k in map(int, w):
        a, b, c, d = b, a + k*b, d, c + k*d
    return a, b, c, d


@cache
def minimum(w):
    """Minimum arm as (a + b sqrt(2))/d for exteriors in digits 1..4."""
    # Extremal arguments (sqrt(2)-1)/2 and 2*(sqrt(2)-1).
    p, q = (2, 1) if len(w) % 2 else (1, 2)
    a, b, c, d = matrix(w)
    x, y, u, v = b*q - a*p, a*p, d*q - c*p, c*p
    den = u*u - 2*v*v
    assert den != 0
    sign = 1 if den > 0 else -1
    return sign*(x*u - 2*y*v), sign*(y*u - x*v), abs(den)


def positive(a, b):
    if b == 0:
        return a > 0
    if a == 0 or a*b > 0:
        return b > 0
    return a > 0 if a*a > 2*b*b else b > 0


@cache
def allowed(w):
    for i, digit in enumerate(w):
        if digit < "3":
            continue
        a, b, p = minimum(w[:i][::-1])
        c, d, q = minimum(w[i+1:])
        if positive(10*(a*q+c*p)+(10*int(digit)-41)*p*q, 10*(b*q+d*p)):
            return False
    return True


@cache
def weight(w):
    if not allowed(w):
        return F(0)
    return F(3, 2)**w.count("12") / matrix(w)[3]**2


@cache
def link(a, b):
    if not allowed(a+b):
        return F(0)
    return (F(matrix(a)[3]*matrix(b)[3], matrix(a+b)[3])**2
            * (F(3, 2) if a[-1]+b[0] == "12" else 1))


@cache
def connected(blocks):
    # Independent recursion by the first segment of (8).
    val = weight("".join(blocks))
    for end in range(1, len(blocks)):
        val -= (connected(blocks[:end])*link(blocks[end-1], blocks[end])
                * weight("".join(blocks[end:])))
    return val


@cache
def interaction(blocks):
    # Exponential of L_J at exponent 1.
    denominator = lambda part: matrix("".join(part))[3]
    return F(denominator(blocks[1:])*denominator(blocks[:-1]),
             denominator(blocks)*denominator(blocks[1:-1]))**2


@cache
def local_product(blocks):
    # Independent product of links and all longer interactions in (10).
    result = F(1)
    for word in blocks:
        result *= weight(word)
    for a, b in zip(blocks, blocks[1:]):
        result *= link(a, b)
    for length in range(3, len(blocks)+1):
        for i in range(len(blocks)-length+1):
            part = blocks[i:i+length]
            if (not allowed("".join(part))
                    and allowed("".join(part[1:]))
                    and allowed("".join(part[:-1]))):
                return F(0)
            result *= interaction(part)
    return result


def evaluate(blocks, circular):
    n = len(blocks)
    alternating = F(0)
    expanded = F(0)
    for mask in range(int(circular), 1 << (n if circular else n-1)):
        cuts = [i for i in range(n) if mask >> i & 1]
        edges = F(1)
        for i in cuts:
            j = i if circular else i+1
            edges *= link(blocks[j-1], blocks[j])
        if not edges:
            continue
        if circular:
            path = blocks + blocks
            ends = cuts + [cuts[0]+n]
        else:
            # For the open word let bit i be the edge after block i.
            path = blocks
            ends = [0]+[i+1 for i in cuts]+[n]
        ordinary = derived = edges
        for left, right in zip(ends, ends[1:]):
            segment = path[left:right]
            assert local_product(segment) == weight("".join(segment))
            ordinary *= weight("".join(segment))
            derived *= connected(segment)
        alternating += (-1)**(len(cuts)+int(circular)) * ordinary
        expanded += derived
    if circular:
        assert alternating == expanded
    else:
        assert alternating == connected(blocks)
        assert expanded == weight("".join(blocks))
    return expanded


def compositions(n):
    if n == 0:
        yield ()
    for k in range(1, n+1):
        for tail in compositions(n-k):
            yield (k,) + tail


def multiply(x, y):
    return [[sum(a*b for a, b in zip(r, s)) for s in zip(*y)] for r in x]


def trace_check(sums, digits):
    # M_k integrates a connected k-block segment with one outgoing link.
    m = {}
    for k, val in sums.items():
        mk = [[F(0) for _ in digits] for _ in digits]
        for start, a in enumerate(digits):
            for tail in product(digits, repeat=k-1):
                blocks = (a,)+tail
                v = connected(blocks)
                for end, b in enumerate(digits):
                    mk[start][end] += v*link(blocks[-1], b)
        m[k] = mk
        result = F(0)
        for partition in compositions(k):
            p = m[partition[0]]
            for j in partition[1:]:
                p = multiply(p, m[j])
            result += F(k, len(partition))*sum(p[i][i] for i in range(3))
        assert result == val


def check():
    digits = tuple("123")
    stats = Counter()
    sums = {}
    for lengths in [(1,)*k for k in range(1, 7)]+[(1, 2, 1), (2, 1, 2, 1), (2, 2, 2)]:
        total = F(0)
        sets = [tuple(map("".join, product(digits, repeat=k))) for k in lengths]
        for blocks in product(*sets):
            stats["words"] += 1
            evaluate(blocks, False)
            total += evaluate(blocks, True)
            if len(blocks) == 2:
                assert not connected(blocks)
            if len(blocks) >= 3 and connected(blocks):
                stats["nonzero_long_corrections"] += 1
            if (not allowed("".join(blocks))
                    and all(allowed(a+b) for a, b in zip(blocks, blocks[1:]))):
                stats["failures_beyond_one_link"] += 1
        if max(lengths) == 1:
            sums[len(lengths)] = total
    trace_check(sums, digits)
    assert stats["failures_beyond_one_link"] and stats["nonzero_long_corrections"]
    return {**stats, "cyclic_approximants": [str(x) for x in sums.values()]}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
