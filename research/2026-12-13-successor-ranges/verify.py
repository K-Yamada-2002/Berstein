"""The same Schecker table and entry test as in #76 on a smaller background language."""
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
from replay import check, selective

BANS = ("1313,3131,21312,31113121,12131113,21113121,12131112,"
        "11131213,31213111,31113122,22131113,311111312,213111113,"
        "111131212,212131111,2111113121,1213111112,311111113121,121311111113").split(",")
ENTRY, HIGH = "43438924447450/10000000000000", "43438983/10000000"
LOW, INWARD = "4.343892444745096282", "4.343892444745096283"
GRAPH = "55c584650ea9f614093e10a26dda69ba85c0a6cc021b8bf720f4ba721c2ce8db"
STEMS = "", "12"
PERIODS = "1112131111", "2313"


def legal(w):
    return all(b not in w for b in BANS)


# Adapted from 2026-12-12-period12/sharp.py. Retain all surviving windows,
# even when they disagree after the common prefix.
def windows(j, known, radius):
    if known.get(j, "3") != "3":
        return [], 0
    todo, survivors, visits = [("", "")], [], 0
    while todo:
        u, v = todo.pop()
        visits += 1
        if 3 + selective.cylinder(u)[1] + selective.cylinder(v)[1] < Q(LOW):
            continue
        if len(u) == len(v) == radius:
            survivors.append((u, v))
            continue
        left = len(u) <= len(v)
        k = j-1-len(u) if left else j+1+len(v)
        for d in known.get(k, "123"):
            a, b = (u+d, v) if left else (u, v+d)
            word = a[::-1]+"3"+b
            mark = len(a)-j
            if known and 0 <= mark < len(word):
                # Only the two outward arms are constrained at the mark.
                ok = legal(word[:mark]) and legal(word[mark+1:])
            else:
                ok = legal(word)
            if ok:
                todo.append((a, b))
    return sorted(survivors), visits


def sharp_guard(pairs):
    # The left periodic tail solves 145x^2+146x-151=0.
    # The right tail is 12 followed by the fixed point of 2313.
    assert selective.equation(PERIODS[0]) == (145, 146, -151)
    assert selective.equation(PERIODS[1]) == (9, 30, -15)
    assert 73**2+145*151 == 4*6806
    t = Q(-5, 3), Q(2, 3)
    assert selective.prepend(PERIODS[1], t) == t and 10*t[1]**2 > t[0]**2
    assert selective.prepend(STEMS[1], t) == (Q(3, 2), -Q(1, 4))
    # 3+(-73+2 sqrt(6806))/145+3/2-sqrt(10)/4, bracketed by rationals.
    from math import isqrt
    d = 10**24
    a, b = isqrt(6806*d*d), isqrt(10*d*d)
    lower = 3+Q(2*a-73*d,145*d)+Q(3,2)-Q(b+1,4*d)
    upper = 3+Q(2*(a+1)-73*d,145*d)+Q(3,2)-Q(b,4*d)
    assert Q(ENTRY) < Q(LOW) < lower < upper < Q(INWARD)
    assert Q(INWARD) < Q("4.343896680136368212") < Q(HIGH)
    radius, common = 14, 11
    memory = max(map(len, BANS))-1
    assert memory == 11 and set(BANS) == {w[::-1] for w in BANS}
    assert all(selective.TAIL[0] <= 1/(d+t) <= selective.TAIL[1]
               for d in (1, 2, 3) for t in selective.TAIL)
    assert 2+2*selective.TAIL[1] < Q(LOW)
    assert selective.cylinder("1")[0] > selective.cylinder("2")[1]
    assert selective.cylinder("2")[0] > selective.cylinder("3")[1]
    left, right = samples = [w+t*7 for w, t in zip(STEMS, PERIODS)]
    assert legal(left[::-1]+"3"+right)
    bulk, visits = windows(0, {}, radius)
    p, q = left[:common], right[:common]
    assert len(bulk) == 36
    assert {(u[:common], v[:common]) for u, v in bulk} == {(p, q), (q, p)}
    for stem, period, word in zip(STEMS, PERIODS, samples):
        assert len(period)%2 == 0
        stop = max(common, len(stem)+memory) + len(period)
        assert len(word) >= max(stop, len(stem)+len(period)+radius)
        for i in range(common, stop):
            order = "321" if i % 2 else "123"
            assert next(d for d in order if legal(word[:i]+d)) == word[i]

    near = 0
    for pair in pairs:
        l, r = pair.split("/")
        for arm in (l, r):
            assert 0 < len(arm) <= radius and legal(arm)
            assert all(arm[::-1] not in w for w in samples)
        known = {0: "3", **{-i: d for i, d in enumerate(l, 1)},
                 **{i: d for i, d in enumerate(r, 1)}}
        for j in range(-radius, radius+1):
            if j:
                remains, count = windows(j, known, radius)
                assert not remains
                near += count
    return dict(radius=radius, residual_bulk=bulk, common=common, bulk_visits=visits,
                near_visits=near, near_positions=2*radius*len(pairs), residual_near=0)


if __name__ == "__main__":
    check(HERE, bans=BANS, graph=GRAPH,
          mask="b85c3bfffcfc83a54b2f5457acfd783d203cb5b7ca61d98275a8e1c0a7de67af",
          states=144, entries=["11132/122112"], low=ENTRY, high=HIGH, guard=sharp_guard,
          ceiling="434389245/100000000", row_count=159779216,
          formula="3+(2*sqrt(6806)-73)/145+3/2-sqrt(10)/4",
          inward=INWARD, upper="4.3438983", dead=("21213111",))
