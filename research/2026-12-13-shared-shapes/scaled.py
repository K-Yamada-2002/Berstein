"""Move a single exception out along both sides of 2+sqrt(5)."""
from fractions import Fraction as F
import json
from math import ceil, floor
import os
import subprocess
import sys
import tempfile

from departures import HI, LO, LOWER, P, R, S, T, START, scale_tests
from verify import HERE, LEVELS, U, build, digest, hull, matrix, ordinary, run, setup, table

PRECISION = 10**13
LAST = 32


def box(x, y):
    assert x <= y
    return [floor(U*x), ceil(U*y)]


def verify():
    assert sys.byteorder == "little"
    scale_tests()
    assert START == 12 and LAST == 32
    guard = ordinary("one")
    assert F(guard["ceiling"]) < LOWER
    # Of all noncentral threes, only the first 3 on the second arm
    # can be flanked by ones. All later 131s are forbidden.
    rival = 3+hull("1"*12)[1]+hull("112")[1]
    assert rival < LOWER
    assert 3+hull("1")[1]+hull("2")[1] < LOWER
    assert 2+S-P**START*(HI+F(1, PRECISION)) > LOWER
    m, graph = setup("one")
    build(LEVELS/"check.cpp", "check")
    proof = table("one")
    subprocess.run(["patch", "-s", "-o", "scaled.cpp", HERE/"cover.cpp"],
                   input=(HERE/"scaled.patch").read_bytes(), check=True)
    build("scaled.cpp", "scaled")

    words = ("2113", "13112")
    roots = []
    for w, suffix in zip(words, ["13", ""]):
        assert suffix == max((v for v in m["live_contexts"] if w.endswith(v)), key=len)
        i = m["geometry"].index([suffix, len(w)%2, w[-2:]])
        roots.append([w, *matrix(w), i])

    # Singleton exponents through 31. A single symmetric box covers
    # all remaining positive and negative powers.
    intervals = []
    for i in range(START, LAST):
        l, h = R**i, P**i
        intervals.append(box(l, h) if i%2 == 0 else box(-h, -l))
    intervals.append(box(-P**LAST, P**LAST))
    data = [box((S-1)/2, (T-1)/2), box(S, T), [len(intervals)]]
    for p in intervals:
        data.extend([p, [1], *roots])
    low, high = box(2-HI, 2-LO)
    log = run("./scaled", "graph.dat", "levels", str(PRECISION), str(low), str(high),
              str(proof["levels"]), input="".join(" ".join(map(str, v))+"\n" for v in data))
    lines = log.splitlines()
    assert len(lines) == 2*len(intervals)
    checks = []
    for i, p in enumerate(intervals):
        count, peak, h0, h1, nodes, visits, stop = map(int, lines[2*i].split())
        assert 0 < count == int(lines[2*i+1]) and stop >= high
        assert 0 <= h0 <= h1 <= proof["levels"]
        checks.append(dict(n=START+i, parameter=p, bands=count, peak=peak,
                           min_level=h0, max_level=h1, nodes=nodes, visits=visits, stop=stop))
    assert digest("levels") == proof["sha256"]
    return dict(graph=graph, proof=proof, guard=guard, exceptional_upper=str(rival),
                roots=roots, tolerance=str(F(1, PRECISION)), last_box_from=LAST,
                bands=sum(t["bands"] for t in checks), projections=checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(verify(), indent=2))
