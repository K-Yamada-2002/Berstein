"""Exact rational/matrix checks for the literal-prefix diagonal obstruction.

The general proof uses primitive denominator rows and the image (0,1).
Finite enumeration is an independent arithmetic check, not its replacement.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd


def multiply(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def matrix(word):
    result = 1, 0, 0, 1
    for digit in word:
        result = multiply(result, (0, 1, 1, digit))
    return result


def legal(word):
    return all(word[j:j+3] != (1, 3, 1) for j in range(len(word)-2))


def check_pair(left, right):
    a, b, c, d = matrix(left)
    aa, bb, cc, dd = matrix(right)
    assert c > 0 and d > 0 and gcd(c, d) == gcd(cc, dd) == 1
    assert Q(c, d) == Q(cc, dd) and (c, d) == (cc, dd)
    det, other = a*d-b*c, aa*dd-bb*cc
    assert det == (-1)**len(left) and other == (-1)**len(right)
    for tail in (Q(1, 7), Q(1, 2), Q(4, 5)):
        assert 0 < (a*tail+b)/(c*tail+d) < 1
        assert 0 < (aa*tail+bb)/(cc*tail+dd) < 1
    if det == other:
        assert a == aa and b == bb
        return "identical"
    assert a+aa == c and b+bb == d
    return "complementary"


def audit(depth=7):
    groups = defaultdict(list)
    words = 0
    for length in range(1, depth+1):
        for word in product((1, 2, 3), repeat=length):
            a, b, c, d = matrix(word)
            assert a*d-b*c == (-1)**length and gcd(c, d) == 1
            groups[Q(c, d)].append(word)
            words += 1
    counts = {"identical": 0, "complementary": 0}
    for group in groups.values():
        for j, left in enumerate(group):
            for right in group[j:]:
                kind = check_pair(left, right)
                counts[kind] += 1
                if left[0] != right[0]:
                    assert kind == "complementary"
    root_records = []
    for left, right in (((1, 2, 2, 1), (3, 2, 1)),
                        ((1, 2, 2, 2), (3, 2, 2))):
        assert legal(left) and legal(right) and check_pair(left, right) == "complementary"
        checked = 0
        for length in range(5):
            for extension in product((1, 2, 3), repeat=length):
                if legal(left+extension) and legal(right+extension):
                    assert check_pair(left+extension, right+extension) == "complementary"
                    checked += 1
        _, _, c, d = matrix(left)
        root_records.append({"left": list(left), "right": list(right), "r": str(Q(c, d)),
                             "same_denominator_row": [c, d], "centre": "1", "S": "1",
                             "legal_common_extensions_checked": checked})
    return {"words": words, "equal_shape_pairs": counts, "roots": root_records}
