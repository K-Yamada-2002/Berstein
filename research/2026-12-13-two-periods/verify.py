"""Two physical entries, with ordinary maximizing periods 11111213 and 2313."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-13-nine-letter"))
from fixed import check, selective

BANS = ("1313,3131,21312,31113121,12131113,21113121,12131112,11131213,31213111,"
        "31113122,22131113,311111312,213111113,111131212,212131111").split(",")
ENTRY, HIGH = "21728934886721/5000000000000", "108657/25000"
INWARD = "4.345786977344251017"
GRAPH = "ddebb052f143b0d988ac7818c4fafc26e37a2c81d6c9ecb0ae00df97befc666a"
MASK = "08c18def1ef79f49e47cd26662069b558d18932b89d3524a99d8c9edd5d04046"
FORMULA = "3+(8*sqrt(62)-45)/29+(18092-2*sqrt(10))/24933"


def radical(k):
    scale = 10**24
    a = isqrt(k*scale**2)
    assert 0 < a*a < k*scale**2 < (a+1)**2
    return Q(a, scale), Q(a+1, scale)


def sharp_guard(pairs):
    cycles = ("", "11111213"), ("12111312", "2313")
    # First fixed point solves 29 x^2 + 90 x - 67 = 0.
    a, b, c = selective.equation(cycles[0][1])
    assert (a, b, c) == (29, 90, -67) and b*b-4*a*c == 16**2*62
    t = Q(-5, 3), Q(2, 3)
    assert selective.prepend(cycles[1][1], t) == t and 10*t[1]**2 > t[0]**2
    assert selective.prepend(cycles[1][0], t) == (Q(18092, 24933), -Q(2, 24933))

    x, X = radical(62)
    y, Y = radical(10)
    low = Q("4.345786977344251016")
    assert Q(ENTRY) < low < 3+(8*x-45)/29+(18092-2*Y)/24933
    assert 3+(8*X-45)/29+(18092-2*y)/24933 < Q(INWARD)
    assert Q(INWARD) < Q("4.346273025316166716") < Q(HIGH)

    def legal(word):
        return all(w not in word for w in BANS)

    radius, memory = 8, max(map(len, BANS))-1
    assert memory == 8 and set(BANS) == {w[::-1] for w in BANS}
    assert all(selective.TAIL[0] <= 1/(d+t) <= selective.TAIL[1]
               for d in (1, 2, 3) for t in selective.TAIL)
    assert 2+2*selective.TAIL[1] < low
    assert selective.cylinder("1")[0] > selective.cylinder("2")[1]
    assert selective.cylinder("2")[0] > selective.cylinder("3")[1]
    left, right = samples = [stem+period*7 for stem, period in cycles]
    assert legal(left[::-1]+"3"+right)
    for (stem, period), word in zip(cycles, samples):
        stop = max(radius, len(stem)+memory)+len(period)
        assert len(period)%2 == 0 and len(word) >= max(stop, len(stem)+len(period)+radius)
        for i in range(radius, stop):
            order = "123" if i % 2 == 0 else "321"
            assert next(d for d in order if legal(word[:i]+d)) == word[i]
    return selective.check_windows(legal, pairs, left, right, low**2, radius)


if __name__ == "__main__":
    check(HERE, bans=BANS, graph=GRAPH, mask=MASK, states=116,
          entries=["1222/11132", "111321/12223"], low=ENTRY, high=HIGH, guard=sharp_guard,
          ceiling="21728934887/5000000000", row_count=104405541,
          formula=FORMULA, inward=INWARD, upper="4.34628", dead=("21213111",))
