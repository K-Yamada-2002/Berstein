"""Recover the five exact thresholds as x + y sqrt(10)."""
from fractions import Fraction as Q
import json

from thresholds import A, C, HERE, L, U, arms, corner, tail


def reciprocal(z):
    x, y = z
    norm = x*x - 10*y*y
    return x/norm, -y/norm


def positive(z):
    x, y = z
    if x >= 0 and y >= 0:
        return bool(x or y)
    if x <= 0 and y <= 0:
        return False
    return x*x > 10*y*y if x > 0 else 10*y*y > x*x


def exact_arm(w, high):
    greedy = tail(w[-9:], len(w) % 2 != high)
    # Equal last nine digits and equal parity force all subsequent
    # greedy decisions to repeat. Start the period at a 2313 phase.
    i = next(j for j in range(9, len(greedy)-3)
             if greedy[j:j+4] == "2313" and greedy[j-9:j] == greedy[j-5:j+4])
    value = Q(-5, 3), Q(2, 3)
    def prepend(word, z):
        for k in map(int, reversed(word)):
            z = reciprocal((k+z[0], z[1]))
        return z
    assert positive(value) and prepend("2313", value) == value
    return prepend(w+greedy[:i], value)


def height(pair, high):
    return corner.add((Q(3), Q(0)), corner.add(*(exact_arm(w, high) for w in pair)))


def minus(p, q, divisor=1):
    return tuple((x-y)/divisor for x, y in zip(p, q))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    receipt = json.loads((HERE/"thresholds.json").read_text())
    a, b, c = height(arms(A), False), height(arms(A), True), height(arms(C), False)
    values = [minus((Q(U), 0), b), minus(c, b, 2), minus(a, (Q(L), 0))]
    for g in receipt["gaps"]:
        values.append(minus(height(g["minimum"], False), height(g["maximum"], True), 2))
    for (lo, hi), z in zip(receipt["errors"], values, strict=True):
        assert positive(minus(z, (Q(lo), 0))) and positive(minus((Q(hi), 0), z))
    print(json.dumps([dict(x=str(x), y=str(y)) for x, y in values], indent=2))


if __name__ == "__main__":
    main()
