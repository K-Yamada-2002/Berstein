"""One root, with independent fractional maps on its two arms."""
from fractions import Fraction as F
from itertools import product
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "2026-12-13-shared-shapes"
sys.path.insert(0, str(PRIOR))
from departures import A, B, P, R, S, T, scale_tests
from scaled import box
from verify import LEVELS, build, digest, hull, matrix, ordinary, run, setup, table

U, V = "111112112", "1111233"
LAST = 32
LO, MID, HI = F(".00275"), F(".0075"), F(".019")


def parameters(n):
    # p=(-r)^n, including the tail interval at LAST.
    p = (R**n, P**n) if n%2 == 0 else (-P**n, -R**n)
    if n == LAST:
        p = (-P**n, P**n)
    out = []
    for word in U, V:
        a, b, c, d = matrix(word)
        assert a*d-b*c == -1
        # [j,k] encloses (d+c*alpha)/(129+50*alpha).
        j, k = (c*A+d)/(50*B+129), (c*B+d)/(50*A+129)
        z = 1-T*c/(c*A+d), 1-S*c/(c*B+d)
        products = [x*y for x, y in product(p, z)]
        l, h = min(products), max(products)
        assert 0 < j <= k and -1 < l <= h < 1
        out.extend([box(S/k, T/j),
                    box(j*(1+A+min(A*l, B*l)), k*(1+B+max(A*h, B*h))),
                    box(j*(1-h), k*(1-l))])
    return out


def project(lo, hi, precision, encoded, levels):
    assert lo*precision > 2*10**9+1
    params = [[*parameters(n), encoded, encoded] for n in range(LAST+1)]
    data = [box(A, B), [len(params)]]+[row for group in params for row in group]
    low, high = box(2-hi, 2-lo)
    log = run("./project", "graph.dat", "levels", str(precision), str(low), str(high),
              str(levels), input="".join(" ".join(map(str, v))+"\n" for v in data))
    lines = log.splitlines()
    assert len(lines) == LAST+1
    reports = []
    for n, line in enumerate(lines):
        count, peak, h0, h1, nodes, visits, stop = map(int, line.split())
        assert count > 0 and stop >= high and 0 <= h0 <= h1 <= levels
        reports.append(dict(n=n, count=count, stop=stop, levels=[h0, h1],
                            peak=peak, nodes=nodes, visits=visits))
    return dict(lo=str(lo), hi=str(hi), precision=precision, runs=reports,
                bands=sum(r["count"] for r in reports))


def verify():
    assert sys.byteorder == "little"
    scale_tests()
    assert matrix(U) == (31, 80, 50, 129) and matrix(V) == (27, 89, 44, 145)
    assert HI*R**2 > LO and LO < MID < HI
    assert HI*R/(50*B+129)**2 > F(".00000028")
    rival = 3+hull("1")[1]+hull("2")[1]
    assert rival < F("4.2336")
    center_low = 3+(31*A+80)/(50*B+129)+(27*A+89)/(44*B+145)
    assert center_low-(HI+F(1, 10**11))/(50*A+129)**2 > F("4.2338")
    assert "131" not in U+"11" and "131" not in V+"11"
    guard = ordinary("one")
    assert F(guard["ceiling"]) < rival
    m, graph = setup("one")
    assert set(m["live_contexts"]) == {"", "1", "13"}
    encoded = ["11", *matrix("11"), m["geometry"].index(["1", 0, "11"])]
    build(LEVELS/"check.cpp", "check")
    proof = table("one")
    assert proof["sha256"] == "13947de3e00990aa419b9e8d8284beeb215c51524375f3fe3161135541f1c4b8"
    subprocess.run(["patch", "-s", "-o", "placements.cpp", PRIOR/"cover.cpp"],
                   input=(HERE/"placements.patch").read_bytes(), check=True)
    build("placements.cpp", "project")
    windows = [project(LO, MID, 730*10**9, encoded, proof["levels"]),
               project(MID, HI, 270*10**9, encoded, proof["levels"])]
    assert digest("levels") == proof["sha256"]
    return dict(graph=graph, proof=proof, guard=guard, rival=str(rival), last_box_from=LAST,
                root=encoded, bands=sum(w["bands"] for w in windows), windows=windows)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(verify(), indent=2))
