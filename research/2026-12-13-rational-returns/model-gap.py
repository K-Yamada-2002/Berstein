"""A complete gap of the five-ban arm model around 43/10."""
from fractions import Fraction as F
from functools import cache
from math import lcm
from pathlib import Path
from verify import DIGITS, RULES, check as check_pair, interval, legal

BANS = RULES["F"]
LEFT = (("1121", "111323"), ("1211", "3313"))
RIGHT = (("112", "1333"), ("12111", "111323"))


def expand(arm, n):
    prefix, period = arm
    assert period
    return (prefix + period*(n//len(period)+1))[:n]


def same(arm, other):
    n = max(len(arm[0]), len(other[0]))+lcm(len(arm[1]), len(other[1]))
    return expand(arm, n) == expand(other, n)


def equal(pair, target):
    return any(same(pair[0], a) and same(pair[1], b) for a, b in (target, target[::-1]))


@cache
def extreme(prefix, maximum):
    # All proper-prefix states have a legal successor. Only three digits
    # and parity are needed to repeat the greedy choice.
    w = prefix
    seen = {}
    while (w[-3:], len(w) % 2) not in seen:
        seen[w[-3:], len(w) % 2] = len(w)
        order = DIGITS if (len(w) % 2 == 0) == maximum else DIGITS[::-1]
        w += next(d for d in order if legal(w+d, BANS))
    i = seen[w[-3:], len(w) % 2]
    return w[:i], w[i:]


@cache
def bounds(pair):
    a, b = [interval(expand(w, 52)) for w in pair]
    return 3+a[0]+b[0], 3+a[1]+b[1]


def check():
    for p in {b[:i] for b in BANS for i in range(len(b))}:
        assert any(legal(p+d, BANS) for d in DIGITS)
    for p, v in LEFT+RIGHT:
        assert legal(p+v*5, BANS) and p.startswith(("11", "12"))
    a, b = bounds(LEFT)
    c, d = bounds(RIGHT)
    assert a > F("4.299993107976643") and b < F("4.299993107976645")
    assert c > F("4.300020413466863") and d < F("4.300020413466865")
    assert b < F("4.3") < c
    rows = Path(__file__).with_name("pairs.txt").read_text().splitlines()
    row, = [line for line in rows if line.startswith("43/10 ")]
    q, kind, _ = check_pair(row)
    _, _, u, _, p, _, t, _ = row.split()
    assert kind == "S" and p[0] != t[0]
    lo, hi = interval(u+p*6)
    assert b < q-(hi-lo) and q+(hi-lo) < c
    work = [("", "")]
    visits = 0
    ties = [0, 0]
    depth = 0
    while work:
        l, r = work.pop()
        visits += 1
        depth = max(depth, len(l), len(r))
        assert depth <= 16
        high = extreme(l, True), extreme(r, True)
        low = extreme(l, False), extreme(r, False)
        if bounds(high)[1] < a or bounds(low)[0] > d:
            continue
        if equal(high, LEFT):
            ties[0] += 1
            continue
        if equal(low, RIGHT):
            ties[1] += 1
            continue
        for digit in DIGITS:
            x, y = (l+digit, r) if len(l) <= len(r) else (l, r+digit)
            if legal(x, BANS) and legal(y, BANS):
                work.append((x, y))
    assert min(ties) > 0
    print("five-ban model only", visits, "pairs, depth", depth, "ties", ties)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
