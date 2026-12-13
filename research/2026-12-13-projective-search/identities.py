"""Regression checks for the height identity. No spectral membership assumed."""
from fractions import Fraction as Q

from scale import ANCHOR, HERE, U, legal, matrix


def fraction(word, tail):
    for digit in reversed(word):
        tail = 1/(int(digit)+tail)
    return tail


def check(u, v, n, x, y):
    left = "11"+u+"2111"*n
    right = "11"+v+"1112"*n
    assert legal(left) and legal(right)
    _, _, c, d = matrix(right)
    k = d-c
    p = Q(d-2*c, k)
    assert Q(ANCHOR[0], U) <= p <= Q(ANCHOR[1], U)
    first = fraction("11", y)
    second = Q(6, 5)-fraction("11", x)
    actual = 3+fraction(left, x)+fraction(right, y)
    projected = Q(21, 5)+(first/(1-p*first)-second/(1-p*second))/(k*k)
    assert actual == projected


def families():
    stages = []
    lines = iter((HERE/"routes.txt").read_text().splitlines())
    for w in lines:
        if w.startswith("target"):
            continue
        _, n, count = w.split()
        stages.append([next(lines).split() for _ in range(int(count))])
        if n == "0":
            yield stages[::-1]
            stages = []


def test():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    total = 0
    for chain in families():
        # Visit every selected pair at least once, without expanding all products.
        for i in range(max(map(len, chain))):
            u, v = "2111", "1112"
            for stage in chain:
                a, b = stage[i % len(stage)]
                u += a
                v += b
            for n in (0, 1, 7, 56):
                for x, y in ((Q(1, 4), Q(4, 5)), (Q(4, 5), Q(1, 4)), (Q(4, 9), Q(5, 12))):
                    check(u, v, n, x, y)
                    total += 1
    assert total == 1188
    print(total, "exact identity checks")


if __name__ == "__main__":
    test()
