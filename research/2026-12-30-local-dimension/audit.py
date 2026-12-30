"""Check constants from the previous computation and the example thresholds.

This small check reads the recorded costs. It does not regenerate them.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path


def costs():
    here = Path(__file__).resolve().parent.parent / "2026-12-28-split-bounds"
    expected = {
        "check.cpp": "c1aade9daf649d102ac81c7ca592b92911c0b6b895b68bb8f57a91337523eb3b",
        "result.txt": "fbd1d261f6c2ea3f8a7edc8d6927b70ca2200079128d34e92b32fd61bd222cb6",
    }
    for name, value in expected.items():
        assert sha256((here / name).read_bytes()).hexdigest() == value
    rows = [s.split() for s in (here / "result.txt").read_text().splitlines()]
    assert len(rows) == 18
    maxima = []
    for d in (1, 2):
        left = 4127328000
        largest = 0
        for row in rows:
            if row[1] != str(d):
                continue
            assert int(row[2]) == left
            left = int(row[3])
            assert row[8] == "depth" and int(row[9]) <= 22
            assert int(row[11]) <= 30 and row[12] == "cost"
            largest = max(largest, int(row[13]))
        assert left == 4216371000
        maxima.append(largest)
    assert maxima == [999999994, 999998794]
    rho = F(max(maxima), 10**9)
    sigma = F(1, 25)
    sigma0 = sigma - F(1, 2 * 10**10)
    sigma1 = sigma - F(1, 4 * 10**10)
    assert F(1263, 1000)**2 * F(99, 100)**25 > 1
    assert F(99, 100) < rho
    # log(16) < 3 and exp(z) <= 1/(1-z).
    z = 30 * 3 * (sigma - sigma0)
    assert 0 < z < 1 and rho / (1 - z) < 1
    assert sigma0 < sigma1 < sigma and F(674, 1000) + sigma0 < F(714, 1000)
    print("costs", *maxima, "adjusted upper bound", rho / (1 - z))
    print("exponents", sigma0, sigma1)


def sqrt_interval(n):
    scale = 10**24
    t = isqrt(n * scale**2)
    assert t**2 < n * scale**2 < (t + 1)**2
    return F(t, scale), F(t + 1, scale)


def examples():
    lo3, hi3 = sqrt_interval(3)
    low, high = sqrt_interval(13)
    s, t = (low - 3) / 2, (high - 3) / 2
    assert 3 + (hi3 - 1) + t < F(41, 10)
    assert 3 + F(2, 3) + t < 4
    a = (1 + s) / (2 + s)
    b = (1 + t) / (2 + t)
    assert 3 + b + 1 / (2 + (lo3 - 1) / 2) < 4
    left = 3 + a + 1 / hi3
    right = 3 + b + hi3 - 1
    assert left > F("4.14309172327896")
    assert right < F("4.29779226165822")
    print("crossing between 4.14309172327896 and 4.29779226165822")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("checks require assertions")
    costs()
    examples()
