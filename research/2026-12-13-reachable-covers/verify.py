"""The same Schecker table and entry test as in #77 with a shortened pair."""
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
from replay import check, selective

BANS = ("1313,3131,21312,31113121,12131113,21113121,12131112,"
        "11131213,31213111,31113122,22131113,311111312,213111113,"
        "111131212,212131111,2111113121,1213111112,11111113121,12131111111").split(",")
ENTRY, HIGH = "43438920323206/10000000000000", "43438983/10000000"
LOW, INWARD = "4.343892032320643312", "4.343892032320643313"
GRAPH = "fd3eb24055a4c9e8970f24b8a634dd4c3a00a046012801fd7c86b6853a81515a"
STEMS = "111213111111", "12"
PERIOD = "2313"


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
    # Coefficients of 1 and sqrt(10).
    t = Q(-5, 3), Q(2, 3)
    assert selective.prepend(PERIOD, t) == t and 10*t[1]**2 > t[0]**2
    (x, u), (y, v) = [selective.prepend(w, t) for w in STEMS]
    a, b = 3+x+y, u+v
    assert (a, b) == (Q(1254704, 244369), -Q(122185, 488738))
    assert Q(ENTRY) < Q(LOW) < Q(INWARD) < a and b < 0
    assert (a-Q(INWARD))**2 < 10*b*b < (a-Q(LOW))**2
    assert Q(INWARD) < Q("4.343892444745096283") < Q(HIGH)
    radius, common = 13, 10
    memory = max(map(len, BANS))-1
    assert memory == 10 and set(BANS) == {w[::-1] for w in BANS}
    assert all(selective.TAIL[0] <= 1/(d+t) <= selective.TAIL[1]
               for d in (1, 2, 3) for t in selective.TAIL)
    assert 2+2*selective.TAIL[1] < Q(LOW)
    assert selective.cylinder("1")[0] > selective.cylinder("2")[1]
    assert selective.cylinder("2")[0] > selective.cylinder("3")[1]
    left, right = samples = [w+PERIOD*7 for w in STEMS]
    assert legal(left[::-1]+"3"+right)
    bulk, visits = windows(0, {}, radius)
    p, q = left[:common], right[:common]
    assert len(bulk) == 18
    assert {(u[:common], v[:common]) for u, v in bulk} == {(p, q), (q, p)}
    for stem, word in zip(STEMS, samples):
        stop = max(common, len(stem)+memory) + len(PERIOD)
        assert len(word) >= max(stop, len(stem)+len(PERIOD)+radius)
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
          mask="1f5dbb880e5f09482dcaa61dadfb86c871064de8b9990b386416149b3f462f7c",
          states=142, entries=["11132/122112"], low=ENTRY, high=HIGH, guard=sharp_guard,
          ceiling="434389204/100000000", row_count=152376452,
          formula="(2509408-122185*sqrt(10))/488738",
          inward=INWARD, upper="4.3438983", dead=("21213111",))
