"""Apply the conjugate test to 15 established left endpoints. No gap search."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent

# Prefix, period, read outwards from the central digit 3.
LEFT = {
    "g491": ("4.080491870935330833", "12113", "323111", "2132132112", "3313"),
    "g500": ("4.0805000222825689005", "1211331132", "231113", "21321331", "3313"),
    "g501": ("4.080501026073483116", "12113311", "3313", "2132133", "113231"),
    "gap1": ("4.080530811931707961", "123311231111", "3313", "21111332233", "113231"),
    "g538": ("4.080538041498893219", "1233111121", "3313", "2111133111", "3313"),
    "g623a": ("4.080623060420231030", "1233121212", "1333", "211113321321", "111323"),
    "g623b": ("4.080623164497901317", "12331212", "1333", "211113321321", "111323"),
    "gap2": ("4.080629633322034699", "123312212312", "231113", "21111321", "3313"),
    "gap3": ("4.080629746426410048", "123312211132", "3313", "21111321321111", "3313"),
    "alpha": ("4.520794225892001377", "121213321312131", "311131312131",
              "131212331312131", "311131312131"),
    "next": ("4.520794233099151214", "121213321313121213131211", "131312131311",
             "1312123313121313111", "313121313111"),
    "rank1": ("4.521039005773764807", "", "12121313", "", "13121213"),
    "rank2": ("4.521338276406697773", "1213443113", "131213131113",
              "1312311313", "121313111313"),
    "rank3": ("4.521715440484506773", "12133313", "121313111313",
              "13123313", "121313111313"),
    "rank4": ("4.521294742983180298", "1213443113", "131213131113",
              "1312312313", "121313111313"),
}


def arm(head, period):
    p, q, r, s = 1, 0, 0, 1
    for digit in map(int, period[::-1]):
        p, q, r, s = r, s, p+digit*r, q+digit*s
    assert p*s-q*r == (-1)**len(period) and min(r, q) > 0
    # r X^2 + (s-p) X - q = 0. Take the positive root.
    delta = (s-p)**2 + 4*r*q
    root, mult = delta, 1
    k = 2
    while k*k <= root:
        while root % (k*k) == 0:
            root //= k*k
            mult *= k
        k += 1
    assert root > 1 and mult*mult*root == delta
    u, v = F(p-s, 2*r), F(mult, 2*r)
    for digit in map(int, head[::-1]):
        u += digit
        norm = u*u-root*v*v
        u, v = u/norm, -v/norm
    assert v
    return u, v, root


def main():
    earlier = HERE.parent / '2026-12-28-largest' / 'order.json'
    ranked = json.loads(earlier.read_text())['gaps']
    unit = 10**50
    out = {}
    for key, (decimal, a, b, c, d) in LEFT.items():
        u, v, k = arm(a, b)
        x, y, m = arm(c, d)
        trace = 3+u+x
        terms = {k: v, m: y} if k != m else {k: v+y}
        terms = {r: t for r, t in sorted(terms.items()) if t}
        lo = hi = trace
        for r, t in terms.items():
            i = isqrt(r*unit**2)
            lo += t*F(i+(t < 0), unit)
            hi += t*F(i+(t > 0), unit)
        assert F(decimal)-F(1, 10**18) < lo <= hi < F(decimal)+F(1, 10**18), key
        assert trace >= 0
        if key.startswith('rank'):
            gap = ranked[int(key[-1])-1]
            h, j, r = gap['radicals'][0]
            assert trace == F(h) and terms == {r: F(j)}
        assert (trace == 0) == (key == "rank1")
        out[key] = dict(mean=str(trace), roots={str(r): str(t) for r, t in terms.items()},
                        degree=2**len(terms), admissible=trace == 0)
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(main(), indent=2))
