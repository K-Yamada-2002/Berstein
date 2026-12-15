"""Check the proposed entry and sharp guard independently of any search mask."""
from collections import Counter
from fractions import Fraction as Q
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-15-sharp-frontier"))
import cuts

BANS = set("""
1313 3131 21312 31113121 12131113 21113121 12131112 11131213 31213111
31113122 22131113 11131212 21213111 111312111 111213111 2111312231 1322131112
""".split())
ROOT = ("12211", "11132")
STEMS = ("11121311", "1223")
LOW = Q("4.343461952988399152")
HIGH = Q("4.343895")


def count64(bans):
    # Finite words, including ones that cannot extend indefinitely.
    prefixes = sorted({b[:i] for b in bans for i in range(len(b))}, key=len, reverse=True)
    transitions = {s: [next(t for t in prefixes if (s+d).endswith(t))
                       for d in "123" if cuts.legal(s+d, bans)] for s in prefixes}
    counts = Counter({"": 1})
    for _ in range(64):
        new = Counter()
        for s, n in counts.items():
            for t in transitions[s]:
                new[t] += n
        counts = new
    return sum(counts.values())


def physical(pair, k, g):
    # Enclose extrema by greedy prefixes
    # and check that each prefix admits the indicated infinite continuation.
    minima, maxima, denominators = [], [], []
    for arm in pair:
        assert cuts.legal(arm, BANS)
        for order, out in (("123", minima), ("321", maxima)):
            w = arm
            for _ in range(12):
                choices = order if len(w) % 2 else order[::-1]
                w += next(d for d in choices if cuts.legal(w+d, BANS))
            assert cuts.legal(w+"2"*max(map(len, BANS)), BANS)
            out.append(cuts.selective.cylinder(w))
            if out is minima:
                c, d = 0, 1
                for digit in map(int, arm):
                    c, d = d, c+digit*d
                tail = cuts.selective.cylinder(w[len(arm):])
                denominators.append([(c*x+d)**2 for x in tail])
    p, q = denominators
    pitch = Q(509, 500)
    assert pitch**k < p[0]/q[1] < p[1]/q[0] < pitch**(k+1)
    cuts.ROOT = pair
    shapes = cuts.shapes(BANS)
    assert shapes == dict(sides=125, geometry=g)

    def knot(i, side):
        return 3+sum(((64-i)*a[side]+i*b[side])/64 for a, b in zip(minima, maxima))

    return knot, dict(root=pair, **shapes, ratio_bin=k,
                      ratio=[str(p[0]/q[1]), str(p[1]/q[0])])


def entry():
    knot, data = physical(ROOT, -34, 7290)
    assert knot(14, 1) < LOW < LOW+Q(1, 10**18) < knot(15, 0)
    assert knot(32, 1) < HIGH < knot(33, 0)
    # Follow the actual prefixes on the dependency path from root atom 18.
    left, right = ROOT
    _, step = physical((left+"11", right), 74, 290)
    missed, extra = physical((left+"11", right+"2"), -4, 291)
    direct, needed = physical((left+"11", right+"11"), -36, 308)
    assert knot(19, 1) < Q("4.34357") < Q("4.34367") < missed(0, 0)
    assert direct(18, 1) < knot(18, 0) and knot(19, 1) < direct(26, 0)
    return dict(**data, atoms=[14, 32], first_upper=str(knot(14, 1)),
                end_lower=str(knot(33, 0)), closure="UNKNOWN",
                atom18=dict(first=step, disjoint=extra, sufficient=dict(**needed, atoms=[18, 25])))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cuts.ROOT = ROOT
    coefficients = cuts.bound(STEMS, LOW)
    cuts.sample(STEMS, cuts.PERIOD, BANS)
    guard = cuts.sharp(BANS, STEMS, LOW, 10)
    guard_script = HERE.parent / "2026-12-04-finite-guard" / "finite-guard.py"
    check = json.loads(subprocess.check_output([
        sys.executable, "-B", guard_script, str(Q("4.343462")), "18",
        "/".join(ROOT), ",".join(sorted(BANS))]))
    pads = check["padding"]
    assert check["passed"] and pads["pairs"] == 64**2
    assert set(pads["pads"]) == {b[:i] for b in BANS for i in range(len(b))}
    previous = cuts.BASE17 | {"2213111213", "3121113122"}
    print(json.dumps(dict(bans=sorted(BANS), stems=STEMS, period=cuts.PERIOD,
                          coefficients=coefficients, floor=str(LOW), guard=guard,
                          padding_pairs=pads["pairs"], entry=entry(),
                          finite_words_64=dict(previous=count64(previous), candidate=count64(BANS))),
                     indent=2))


if __name__ == "__main__":
    main()
