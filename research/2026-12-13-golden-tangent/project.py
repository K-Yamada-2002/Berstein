"""Uniform relative error at 2+sqrt(5), with at most one extra 131."""
from fractions import Fraction as F
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "2026-12-13-shared-shapes"
sys.path.insert(0, str(SHARED))
from departures import P, R, S, T, scale_tests
from scaled import box
from verify import LEVELS, build, digest, hull, matrix, ordinary, run, setup, table

LAST = 30
LOW, MID, HIGH = F(".025"), F(".065"), F(".172")
PARTIAL = F(".047")
GUARD = F("4.234")
STEMS = """11/11 11/23 12/21 12/22 12/23 13/21 13/22 13/23
121111113112/21 12/21111113112 12111111113112/21 12/2111111113112
12/211111111113112 12/21111111111113112 12/2111111111111113112
12111111111111113112/21 121111111111113112/21 1211111111113112/21
13112/21 11/112111131111 1311112/21 1211113112/21""".split()


def menu(m):
    assert set(m["live_contexts"]) == {"", "1", "13"}
    assert STEMS[0] == "11/11" and len(set(STEMS)) == len(STEMS) == 22
    # Every 3 outside a 131 has a neighbour >=2.
    assert 3+hull("1")[1]+hull("2")[1] < GUARD
    roots, rivals = [], {}
    for pair in STEMS:
        left, right = pair.split("/")
        row = []
        for w in left, right:
            assert len(w) >= 2 and set(w) <= set("123") and matrix(w)[-1] <= 4000000
            suffix = max((v for v in m["live_contexts"] if w.endswith(v)), key=len)
            i = m["geometry"].index([suffix, len(w)%2, w[-2:]])
            row.extend([w, *matrix(w), i])
            # The five digits before each stem may stand for any longer
            # string of ones. Even the first 3 of a stem must be tested.
            z = "11111"+w
            for j in range(5, len(z)-1):
                if z[j-1:j+2] == "131":
                    assert pair not in rivals
                    bound = 3+hull(z[:j][::-1])[1]+hull(z[j+1:])[1]
                    assert bound < GUARD
                    rivals[pair] = dict(stem=w, offset=j-4, upper=str(bound))
        roots.append(row)
    return roots, rivals


def cell(i):
    if i == LAST:
        return box(-P**i, P**i)
    return box(R**i, P**i) if i%2 == 0 else box(-P**i, -R**i)


def check_window(lo, hi, precision, roots, exponents, levels):
    # The n=4 fragment uses only 11/11.
    assert lo*precision > 4*10**9+1
    assert 2+S-P**exponents[0]*(hi+F(1, precision)) > (F("4.235") if exponents[0] == 4 else GUARD)
    if exponents[0] == 4:
        assert exponents == [4] and len(roots) == 1
        assert 3+hull("1")[1]+hull("2")[1] < F("4.235")
    data = [box((S-1)/2, (T-1)/2), box(S, T), [len(exponents)]]
    for i in exponents:
        data.extend([cell(i), [len(roots)], *roots])
    lower, upper = box(2-hi, 2-lo)
    log = run("./scaled", "graph.dat", "levels", str(precision), str(lower), str(upper),
              str(levels), input="".join(" ".join(map(str, v))+"\n" for v in data))
    lines = log.splitlines()
    assert len(lines) == 2*len(exponents)
    reports = []
    for k, i in enumerate(exponents):
        bands, peak, h0, h1, nodes, visits, stop = map(int, lines[2*k].split())
        hits = list(map(int, lines[2*k+1].split()))
        assert len(hits) == len(roots) and min(hits) >= 0
        assert sum(hits) == bands > 0 and stop >= upper and 0 <= h0 <= h1 <= levels
        reports.append(dict(n=i, box=cell(i), bands=bands, stop=stop, levels=[h0, h1],
                            hits=hits, peak=peak, nodes=nodes, visits=visits))
    return dict(lo=str(lo), hi=str(hi), precision=precision,
                bands=sum(t["bands"] for t in reports), projections=reports)


def verify():
    assert sys.byteorder == "little"
    scale_tests()
    assert HIGH*R**2 > LOW and LOW < PARTIAL < HIGH
    assert min(PARTIAL*R**4, HIGH*R**5) > F(".001")
    # The tail box also contains the linearized map p=0.
    assert cell(LAST)[0] < 0 < cell(LAST)[1]
    guard = ordinary("one")
    assert F(guard["ceiling"]) < F("4.235")
    m, graph = setup("one")
    roots, rivals = menu(m)
    build(LEVELS/"check.cpp", "check")
    proof = table("one")
    assert proof["sha256"] == "13947de3e00990aa419b9e8d8284beeb215c51524375f3fe3161135541f1c4b8"
    subprocess.run(["patch", "-s", "-o", "scaled.cpp", SHARED/"cover.cpp"],
                   input=(SHARED/"scaled.patch").read_bytes(), check=True)
    # Raise the band cap and fail immediately if the fixed menu stalls.
    source = Path("scaled.cpp").read_text()
    assert source.count("count>80000") == 1 and source.count("            read_roots();") == 1
    source = source.replace("count>80000", "count>500000")
    source = source.replace("            read_roots();", '            throw runtime_error("fixed menu exhausted");')
    Path("scaled.cpp").write_text(source)
    build("scaled.cpp", "scaled")
    exponents = list(range(5, LAST+1))
    windows = [
        check_window(LOW, PARTIAL, 165*10**9, roots[:1], [4], proof["levels"]),
        check_window(LOW, MID, 165*10**9, roots, exponents, proof["levels"]),
        check_window(MID, HIGH, 64*10**9, roots, exponents, proof["levels"])
    ]
    assert digest("levels") == proof["sha256"]
    return dict(graph=graph, proof=proof, guard=guard, last_box_from=LAST, stems=STEMS,
                exceptional=rivals, bands=sum(w["bands"] for w in windows), windows=windows)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(verify(), indent=2))
