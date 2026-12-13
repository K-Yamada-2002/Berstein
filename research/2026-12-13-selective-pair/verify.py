"""Verify the selective cut of the 11111213 maximum."""
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
from fixed import check, selective

BANS = ("1313,3131,21312,31113121,12131113,21113121,12131112,"
        "11131213,31213111,31113122,22131113,311111312,213111113,"
        "111131212,212131111,2111113121,1213111112").split(",")
ENTRY, HIGH = "43438966801363/10000000000000", "21729/5000"
INWARD = "4.343896680136368212"
GRAPH = "dec85f02373737905bbcc0211224346a2a55eb50f6b24ee1420879b744ca0c7f"
MASK = "d1cd05621477e8001975fee2fa3339dc40b35ad2f6d369709cb31a230a3796e0"


def sharp_guard(pairs):
    # Pairs stand for a + b sqrt(10). The two prefixes lead into the same 2313 cycle.
    stems = ("1111111312111312", "12111312")
    t = Q(-5, 3), Q(2, 3)
    assert selective.PERIOD == "2313" and selective.prepend("2313", t) == t
    assert 10*t[1]**2 > t[0]**2
    (x, u), (y, v) = [selective.prepend(w, t) for w in stems]
    a, b = 3+x+y, u+v
    assert (a, b) == (Q(62445918793, 14374713911), -Q(23064117, 287494278220))
    low = Q("4.343896680136368211")
    assert Q(ENTRY) < low < Q(INWARD) < a and b < 0
    assert (a-Q(INWARD))**2 < 10*b*b < (a-low)**2
    assert Q(INWARD) < Q("4.345786977344251017") < Q(HIGH)
    # Nine previous digits determine legality for all seventeen bans.
    def legal(word):
        return all(w not in word for w in BANS)

    period = selective.PERIOD
    radius, memory = 12, max(map(len, BANS))-1
    assert memory == 9 and set(BANS) == {w[::-1] for w in BANS}
    assert all(selective.TAIL[0] <= 1/(d+t) <= selective.TAIL[1]
               for d in (1, 2, 3) for t in selective.TAIL)
    assert 2+2*selective.TAIL[1] < low
    assert selective.cylinder("1")[0] > selective.cylinder("2")[1]
    assert selective.cylinder("2")[0] > selective.cylinder("3")[1]
    left, right = samples = [stem+period*7 for stem in stems]
    assert legal(left[::-1]+"3"+right)
    for stem, word in zip(stems, samples):
        stop = max(radius, len(stem)+memory)+len(period)
        assert len(word) >= max(stop, len(stem)+len(period)+radius)
        for i in range(radius, stop):
            order = "123" if i % 2 == 0 else "321"
            assert next(d for d in order if legal(word[:i]+d)) == word[i]
    return selective.check_windows(legal, pairs, left, right, low**2, radius)


if __name__ == "__main__":
    check(HERE, bans=BANS, graph=GRAPH, mask=MASK, states=130,
          entries=["11133/12222", "111122/121212", "111112/121112", "11132/122112"],
          low=ENTRY, high=HIGH, guard=sharp_guard,
          ceiling="217194834007/50000000000", row_count=130553098,
          formula="(1248918375860-23064117*sqrt(10))/287494278220",
          inward=INWARD, upper="4.3458", dead=("21213111",))
