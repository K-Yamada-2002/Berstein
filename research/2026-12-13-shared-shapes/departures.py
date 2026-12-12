"""Forced positions of a second 131 near 2 + sqrt(5). Exact rational audit."""
from fractions import Fraction as F
from functools import cache
from itertools import product
import json

from verify import DIGITS, J, hull

# alpha=(sqrt(5)-1)/2, r=alpha**2 and phi=1+alpha.
S, T = F("2.2360679774997896"), F("2.2360679774997897")
A, B = (S-1)/2, (T-1)/2
R, P = (3-T)/2, (3-S)/2
LO, HI, ERROR = F(".10121"), F(".10127"), F(".000002")
START = 12
ONES = "1"*START
LIMIT = F("4.23607")
LOWER = F("4.23606")


@cache
def linear(w):
    # Outward bounds for sqrt(5)*(alpha-z)/(1+alpha+z).
    lo, hi = hull(w)
    assert hi < A
    return S*(A-hi)/(1+B+hi), T*(B-lo)/(1+A+lo)


def scale_tests():
    assert 0 < S < T and S**2 < 5 < T**2
    assert 0 < R < P < F(".382")
    assert LOWER < 2+S-P**START*HI < 2+T+P**START*HI < LIMIT
    assert all(J[0] <= 1/(i+z) <= J[1] for i in (1, 2, 3) for z in J)
    low = min(linear(d)[0] for d in "23")
    high = max(linear(d)[1] for d in "23")
    assert F(".191") < low < high < F(".422")
    # Bounds for D_k(z) with k>=0 and k>=4 respectively.
    a, b = F(".176"), F(".455")
    assert a < low/(1+low/S) and high/(1-P*high/S) < b
    assert a-P*b > 0 and R**3*(a-P*b) > P**START*HI
    a, b = F(".19"), F(".425")
    assert a < low/(1+P**4*low/S) and high/(1-P**4*high/S) < b
    assert a-P*b > P**2*HI and 2*b*P**4 < LO
    assert a-P**2*b > HI and P**2*(1+P)*b < LO
    assert 2*P**START*high**2/(S-P**START*high) < ERROR
    # Digits 4 and higher cannot occur. The marked digit is 3.
    assert 4+F(2, 5) > LIMIT and 2+2*J[1] < LOWER


def enclosure(x, y, offset):
    a, b = linear(x)
    c, d = linear(y)
    if offset == 0:  # k=n, l=n+1
        return a-P*d, b-R*c
    assert offset == 2  # k=l=n+2
    return R**2*(a+c), P**2*(b+d)


@cache
def excessive(w):
    # Use only the preceding twelve 1s and this departure prefix.
    whole = ONES+w
    return any(3+hull(whole[:j][::-1])[0]+hull(whole[j+1:])[0] > LIMIT
               for j, digit in enumerate(whole) if digit == "3")


def classify():
    queue = list(product("23", "23", (0, 2)))
    leaves = {}
    high = away = 0
    for x, y, k in queue:
        if excessive(x) or excessive(y):
            high += 1
            continue
        a, b = enclosure(x, y, k)
        if a > HI+ERROR or b < LO-ERROR:
            away += 1
            continue
        if min(len(x), len(y)) == 7:
            key = (k, x[:4], y[:4], y[4:5] if y.startswith("2113") else "")
            leaves[key] = leaves.get(key, 0)+1
            continue
        for d in DIGITS:
            queue.append((x+d, y, k) if len(x) <= len(y) else (x, y+d, k))
    assert set(leaves) == {(0, "2113", "3112", ""), (0, "2322", "2113", "1"),
                           (2, "2132", "3111", ""), (2, "3111", "2132", "")}
    assert len(queue) == high+away+sum(leaves.values())+(len(queue)-8)//3
    return dict(nodes=len(queue), excessive=high, outside=away,
                survivors=[[k, x, y+z, n] for (k, x, y, z), n in sorted(leaves.items())])


def exhibit(x, y, k, expected):
    # Continue both stems by arbitrary independent infinite binary words.
    a, b = enclosure(x, y, k)
    assert LO+ERROR < a < b < HI-ERROR
    positions = []
    guards = []
    for w, shift in ((x, k), (y, k or 1)):
        stem = ONES+w
        assert w[-1] in "12"
        for i, digit in enumerate(stem):
            if digit == "3":
                u = 3+hull(stem[:i][::-1])[1]+hull(stem[i+1:])[1]
                assert u < LOWER
                guards.append(str(u))
                if stem[i-1:i+2] == "131":
                    positions.append(shift+i-START+1)
    assert positions == [expected]
    return dict(stems=[x, y], extra_ones=[k, k or 1], forced_offset=expected,
                other_threes=guards)


def verify():
    scale_tests()
    return dict(n_min=START, interval=list(map(str, [LO, HI])),
                linearization_error=str(ERROR), classification=classify(),
                witnesses=[exhibit("21132111", "3112211", 0, 2),
                           exhibit("213231", "311112", 2, 3),
                           exhibit("2322211", "2113112", 0, 5)])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    print(json.dumps(verify(), indent=2))
