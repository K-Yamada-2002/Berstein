"""Exact plateaus of the minimum forbidden word length at 21/5."""
from fractions import Fraction as Q
from itertools import product
import json

from memory import mul, nonnegative, power, fiber
from returns import paired, S0, S1

I = ((5, 19), (19, 24))
ROOT = (-5, 6, 0, 5)
SCALE = 6000
INVERSE = (5, -2)
# One row per rotation of the slow returns, in hundredths.
SEEDS = [
    ((0, 5, 5, 4), "1121", "1211", 314, 228),
    ((-3, 4, 4, 3), "2111", "1112", 182, 202),
    ((-3, 4, 4, 3), "1112", "2111", 202, 182),
    ((-4, 5, 5, 0), "1211", "1121", 228, 314),
    ((1, -5, -4, -5), "1112", "1121", 582, 338),
    ((5, -5, -4, -1), "1121", "1112", 338, 582),
    ((-10, 7, 5, -1), "1121", "1112", 382, 1151),
    ((5, -4, -5, -1), "2111", "1211", 437, 659),
]


def linear(x, a, y, b):
    return a*x[0]+b*y[0], a*x[1]+b*y[1]


def le(x, y):
    return nonnegative(y[0]-x[0], y[1]-x[1])


def eigen(word, hundredths):
    a, b, c, d = paired["matrix"](word)
    assert a+d == 10 and a*d-b*c == 1
    size = SCALE*hundredths//100
    assert size % b == 0
    return ((5-d)*(size//b), 2*(size//b)), (size, 0)


def put(table, t, row):
    def below(r, s):
        return all(le(x, y) for x, y in zip(r, s))

    rows = table.setdefault(t, [])
    if any(below(w, row) for w in rows):
        return False
    rows[:] = [w for w in rows if not below(row, w)]
    rows.append(row)
    return True


def advance(table, count):
    for _ in range(count):
        new = {}
        for (a, b, c, d), rows in table.items():
            left = abs(c+2*d) < 10
            for i in (1, 2, 3):
                # Keep the sign of the displacement numerator.
                child = (b, a+i*b, d, c+i*d) if left else (i*a-c, i*b-d, -a, -b)
                if not fiber["hits"](child):
                    continue
                for A, B, C, D in rows:
                    row = ((B, linear(A, 1, B, i), C, D) if left else
                           (A, B, D, linear(C, 1, D, i)))
                    put(new, child, row)
        table = new
    return table


def rows(table):
    for t, group in table.items():
        for r in group:
            yield t, r


def divide(r):
    return tuple(mul(x, INVERSE) for x in r)


def certificate():
    start = advance({ROOT: [((0, 0), (SCALE, 0))*2]}, 4)
    table = {t: group.copy() for t, group in start.items()}
    for t, u, v, p, q in SEEDS:
        put(table, t, eigen(u, p)+eigen(v, q))
    for _ in range(16):
        changed = False
        for t, r in rows(advance(table, 8)):
            changed |= put(table, t, divide(r))
        if not changed:
            return start, table
    raise AssertionError("No closed family")


def check(start, table):
    for _, r in rows(table):
        assert all(x != (0, 0) and nonnegative(*x) for x in r)
        assert all(le((5*SCALE//4, 0), x) for x in r[1::2])
    proof = {}
    for name, tests in (("start", start), ("step", advance(table, 8))):
        count = 0
        for t, r in rows(tests):
            bound = r if name == "start" else divide(r)
            assert any(all(le(x, y) for x, y in zip(w, bound)) for w in table[t])
            count += 1
        proof[name] = count
    return proof


def corners(digit):
    if digit == 0:
        return I
    return [(u, x+digit*u) for x, u in I]


def terminal(t, row, left, right):
    a, b, c, d = t
    A, B, C, D = row
    high = low = False
    for (x, u), (y, v) in product(corners(left), corners(right)):
        num = ((c*x+d*u)*y-(a*x+b*u)*v)*SCALE**2*2000
        den = mul((5, 0), mul(linear(A, x, B, u), linear(C, y, D, v)))
        high |= le(den, (num, 0))
        low |= le(den, (-num, 0))
    return low, high


def upper():
    start, table = certificate()
    summary = check(start, table)
    tests = pairs = 0
    for t, r in rows(advance(table, 7)):
        tests += 1
        for i, j in product((1, 2, 3), repeat=2):
            if terminal(t, r, i, 0)[0] and terminal(t, r, 0, j)[0]:
                assert not terminal(t, r, i, j)[1]
            pairs += 1
    return dict(forms=len(table), rows=sum(map(len, table.values())),
                **summary, final_rows=tests, digit_pairs=pairs)



# Relative to the end of (2111 / 1112)^n. Complete each with infinitely many 2s.
HIGH = ("1112111", "2112313")
LOW = [("1111323", HIGH[1]), ("11123132", "2111323"), (HIGH[0], "213231")]


def endpoint_rows(word, x):
    # lambda^(-n) times (1,2) F_word^n (x,1)^T is between the
    # evaluations at n=0 and the Perron projection.
    a, b, c, d = paired["matrix"](word)
    assert a+d == 10 and a*d-b*c == 1
    old = x+2
    step = (a+2*c)*x+b+2*d
    limit_bound = (step-(5-2*S1)*old)/(4*S0)
    return max(old, limit_bound)


def lower():
    assert S0*S0 < 6 < S1*S1 and S0 > 2
    assert paired["old"]["BANS"] == ("131", "32313", "31323")
    u, v = "2111", "1112"
    assert paired["matched"](u, v, True) == (2, 5, 3, 8)
    assert paired["matrix"]("11") == (1, 1, 1, 2)
    assert paired["J"] == (4, 3, 3, -4)
    assert LOW[0][0][:3] == HIGH[0][:3] and LOW[0][1] == HIGH[1]
    assert LOW[1][0][:4] == HIGH[0][:4] and LOW[1][1][:3] == HIGH[1][:3]
    assert LOW[2][0] == HIGH[0] and LOW[2][1][:2] == HIGH[1][:2]
    checks = 0
    for left, right in [HIGH, *LOW]:
        sign = 1 if (left, right) == HIGH else -1
        for suffix, word in ((left, u), (right, v)):
            for n in range(3):
                assert paired["legal"]("11"+word*n+suffix+"22222")
        for x, y in product(fiber["bounds"](left), fiber["bounds"](right)):
            num = sign*(4*x*y+3*x+3*y-4)
            assert 1400*num > 5*endpoint_rows(u, x)*endpoint_rows(v, y)
            checks += 1
    assert Q("4.19761") < Q(21, 5)-Q(1, 1400)
    return checks


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert fiber["J"] == tuple(Q(x, u) for x, u in I)
    assert all(fiber["J"][0] <= fiber["bounds"](d)[0] <
               fiber["bounds"](d)[1] <= fiber["J"][1] for d in "123")
    assert mul(INVERSE, (5, 2)) == (1, 0)
    a, b = power(40)
    assert nonnegative(2000*a-10**43, 2000*b)
    assert nonnegative(10**43-1400*a, -1400*b)
    return dict(upper=upper(), lower_corners=lower(), epsilon="1e-43", length=8*20+13)


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
