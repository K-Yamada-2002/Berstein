"""Verify the first extension with a pair of length nine."""
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
from fixed import check, selective

BANS = ("1313,3131,21312,31113121,12131113,21113121,12131112,"
        "11131213,31213111,1111131212,2121311111,31113122,22131113,311111312,213111113").split(",")
ENTRY, HIGH = "43462730253161/10000000000000", "217327/50000"
INWARD = "4.346273025316166716"
GRAPH = "d1607a63f9ff8cbfb8650ac5e9ed6b153cf8768003c2a915000028e8336ef24e"
MASK = "ae0c758df6bee6d1b8ef70741f9d24739a41a32ec62c393f96bf57ab72d2e203"


def sharp_guard(pairs):
    # Pairs stand for a + b sqrt(10). The two prefixes lead into the same 2313 cycle.
    stems = ("1111", "1212131111")
    t = Q(-5, 3), Q(2, 3)
    assert selective.PERIOD == "2313" and selective.prepend("2313", t) == t
    assert 10*t[1]**2 > t[0]**2
    (x, u), (y, v) = [selective.prepend(w, t) for w in stems]
    a, b = 3+x+y, u+v
    assert (a, b) == (Q(153274, 34843), -Q(11617, 696860))
    low = Q("4.346273025316166715")
    assert Q(ENTRY) < low < Q(INWARD) < a and b < 0
    assert (a-Q(INWARD))**2 < 10*b*b < (a-low)**2
    assert Q(INWARD) < Q("4.346528658934342053") < Q(HIGH)
    # Nine previous digits determine legality for all fifteen bans.
    def legal(word):
        return all(w not in word for w in BANS)

    period = selective.PERIOD
    radius, memory = 19, max(map(len, BANS))-1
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
    check(HERE, bans=BANS, graph=GRAPH, mask=MASK, states=126,
          entries=["1222/11132"], low=ENTRY, high=HIGH, guard=sharp_guard,
          ceiling="4346273025317/1000000000000", row_count=123014835,
          formula="(3065480-11617*sqrt(10))/696860", inward=INWARD, upper="4.34654")
