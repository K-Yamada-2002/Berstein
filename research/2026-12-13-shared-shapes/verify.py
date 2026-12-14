"""Uniform absolute error on the target up to the ten-letter interval."""
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
import json
from math import ceil, floor
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "2026-11-29-evening-palindrome" / "src"
BINS = HERE.parent / "2026-12-12-adaptive-bins"
LEVELS = HERE.parent / "2026-12-13-moving-bands"
PY = (sys.executable, "-B")
U = 2**48
B = 10**11
J = F(5, 19), F(19, 24)
DIGITS = "123"
BANS = {"five": ("131", "2132", "2312", "2313", "3132"), "one": ("131",)}
RADIUS = {"five": 2, "one": 3}
N = {"five": 24, "one": 18}
GRAPHS = {
    "five": "850172346eb092ef1d9429cbd121e2f83e0d5e7fe7c6e1e040b1e2a455bc253c",
    "one": "63ece1a8f6662935fb6ae10f4bfa86a85ad51ad8768b5ffb3c778075810e000d",
}


@cache
def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for i in map(int, w):
        a, b, c, d = b, a+b*i, d, c+d*i
    assert a*d-b*c == (-1)**len(w)
    return a, b, c, d


@cache
def hull(w):
    lo, hi = J
    for i in map(int, w[::-1]):
        lo, hi = 1/(i+hi), 1/(i+lo)
    return lo, hi


def legal(w, lang):
    return all(b not in w for b in BANS[lang])


def ordinary(lang):
    # A legal window gives a bound regardless of the remaining digits.
    assert all(J[0] <= 1/(i+z) <= J[1] for i in (1, 2, 3) for z in J)
    bans = BANS[lang]
    assert set(bans) == {w[::-1] for w in bans}
    words = ["".join(t) for t in product(DIGITS, repeat=RADIUS[lang])]
    bound = max(3+hull(x)[1]+hull(y)[1] for x, y in product(words, repeat=2)
                if legal(x[::-1]+"3"+y, lang))
    assert 2+2*J[1] < bound

    # Every sufficiently far cut of an arm has one of these suffixes.
    states = {w[:i] for w in bans for i in range(len(w))}
    pads = {}
    sep = "2"*max(map(len, bans))
    for x in sorted(states):
        pads[x] = next(p for p in ("", "1", "2", "3", "11", "33") if legal(x+p+sep, lang))
    for x, y in product(pads, repeat=2):
        assert legal(x+pads[x]+sep+pads[y][::-1]+y[::-1], lang)
    return dict(ceiling=str(bound), radius=RADIUS[lang], pads=pads, joins=len(pads)**2)


def check_entry(pair, lang):
    # One mark, two arbitrary stems. Ban every occurrence on each arm
    # whose last digit is appended after the stem.
    left, right = pair.split("/")
    for w in (left, right):
        assert len(w) >= 2 and set(w) <= set(DIGITS) and matrix(w)[-1] <= 4000000
    radius = RADIUS[lang]
    exceptions = []
    for sign, x, y in ((1, left, right), (-1, right, left)):
        # At distance n+1 the innermost visible digit is n+1-radius.
        # If every full ban in this short known suffix is absent, all
        # windows centred beyond n are ordinary. At n=2, radius=3,
        # the suffix includes the mark, which cannot start a ban 131.
        suffix = ("3"+y)[-radius:]
        assert legal(suffix, lang)
        if len(y) < radius:
            assert lang == "one" and len(y) == 2

        # Test every completion of a window meeting the end of a stem.
        # Failing the legal-window test triggers a direct comparison.
        ends = []
        for t in map("".join, product(DIGITS, repeat=radius)):
            z = y+t
            if not any(z[:k].endswith(b) for k in range(len(y)+1, len(z)+1)
                       for b in BANS[lang]):
                ends.append(x[::-1]+"3"+z)
        assert ends
        for j, digit in enumerate(y):
            if digit != "3":
                continue
            pos = len(x)+1+j
            assert pos >= radius
            if all(legal(w[pos-radius:pos+radius+1], lang) for w in ends):
                continue

            # Compare both heights at the SAME pair of tail variables.
            # R is the middle word between the two 3s. Reverse = transpose.
            a, b, c, d = matrix(y[:j])
            assert matrix(y[:j][::-1]) == (a, c, b, d)
            gap = F(b-c, d) + hull(x)[0] - hull(y[j+1:])[1]
            assert gap > 0, (pair, sign*(j+1), gap)
            for s, t in product(hull(x), hull(y[j+1:])):
                u = 1/(3+t)
                central = 3+s+(a*u+b)/(c*u+d)
                rival = 3+t+(a+c*(3+s))/(b+d*(3+s))
                assert rival < central
                assert (central-rival)*(b+d*(3+s)) == central*(b-c+d*(s-t))
            exceptions.append([sign*(j+1), str(gap)])
    return exceptions


def run(*cmd, **kwargs):
    return subprocess.check_output(cmd, text=True, **kwargs)


def digest(file):
    return sha256(Path(file).read_bytes()).hexdigest()


def build(src, name):
    run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", SRC, "-I", LEVELS,
        src, "-o", name)


def setup(lang):
    run(*PY, SRC/"generate-selective.py", "raw", ",".join(BANS[lang]), "--memory", "2",
        "--depth", "4", "--spine", "10", "--grid", "64", "--width", "155",
        "--pitch", "509/500", "--shape-steps", "12")
    run(*PY, SRC/"bands-atomic.py", "raw", "atoms")
    run(*PY, SRC/"add-balanced.py", "atoms", "graph", "3/2")
    assert digest("graph.dat") == GRAPHS[lang]
    m = json.loads(Path("graph.json").read_text())
    assert m["forbidden"] == sorted(BANS[lang])
    assert (m["pitch"], m["width"], m["grid"]) == ("509/500", 155, 64)
    assert m["ext"][:4] == ["", "1", "2", "3"]
    assert not m.get("fold") and not m.get("actual_moves")
    # This is the same extra audit as in the moving-bands driver.
    audit = (SRC/"audit-input-unfolded.py").read_text()
    line = "  Ri=state_shape(k);enclose(box(I),Ri)"
    assert audit.count(line) == 1
    Path("audit.py").write_text(audit.replace(line, """  Ri=state_shape(k)
  R=box(I)
  assert 0 <= Ri[0]-R[0] < F(1,U) and 0 <= R[1]-Ri[1] < F(1,U)"""))
    geometry = json.loads(run(*PY, "audit.py", "graph.dat", "graph.json"))
    assert geometry["states"] == N[lang]
    Path("cuts").write_text(run(*PY, BINS/"cuts.py", "graph.json", "2"))
    return m, geometry


def table(lang):
    # The finder was hard-wired to 26 states, the checker is generic.
    source = (LEVELS/"find.cpp").read_text()
    assert source.count("n==26") == 1
    Path("find.cpp").write_text(source.replace("n==26", "n=="+str(N[lang])))
    build("find.cpp", "find")
    log = run("./find", "graph.dat", "cuts", "60", "levels")
    rows = [list(map(int, s.split())) for s in log.splitlines()]
    assert rows[-1][1] == 0 and len(rows) <= 60
    assert Path("levels").stat().st_size == (len(rows)+1)*N[lang]**2*155*8
    fixed = json.loads(run("./check", "graph.dat", "cuts", "levels"))
    assert fixed["failures"] == 0
    return dict(sha256=digest("levels"), levels=len(rows), closure=fixed)


def project(spec, m, proof, guard):
    lang, start, stop = spec["language"], F(spec["start"]), F(spec["stop"])
    assert start < stop and F(guard["ceiling"]) < start-F(1, B)
    contexts = sorted(m["live_contexts"], key=len, reverse=True)
    assert set(contexts) == set(guard["pads"])

    def encode(word):
        suffix = next(s for s in contexts if word.endswith(s))
        i = m["geometry"].index([suffix, len(word)%2, word[-2:]])
        return [word, *matrix(word), i]

    menu, pairs, comparisons = [], [], {}
    for group in [spec["initial"], *spec["supplements"]]:
        menu.append(str(len(group)))
        for pair in group:
            assert pair not in pairs
            pairs.append(pair)
            crossed = check_entry(pair, lang)
            if crossed:
                comparisons[pair] = crossed
            l, r = pair.split("/")
            menu.append(" ".join(map(str, encode(l)+encode(r))))
    low, high = floor((start-3)*U), ceil((stop-3)*U)
    log = run("./cover", "graph.dat", "levels", str(B), str(low), str(high),
              str(proof["levels"]), input="\n".join(menu)+"\n")
    line, uses = log.splitlines()
    bands, peak, hmin, hmax, nodes, visits, final = map(int, line.split())
    counts = list(map(int, uses.split()))
    assert final >= high and sum(counts) == bands and 0 < len(counts) <= len(pairs)
    assert 0 <= hmin <= hmax <= proof["levels"]
    return dict(start=spec["start"], stop=spec["stop"], bands=bands, peak=peak,
                min_level=hmin, max_level=hmax, nodes=nodes, visits=visits,
                final=final, uses=dict(zip(pairs, counts)), comparisons=comparisons)


def verify():
    assert sys.byteorder == "little"
    run(*PY, HERE.parents[1]/"scripts"/"check_upstream.py")
    specs = json.loads((HERE/"entries.json").read_text())
    assert F(specs[0]["start"]) == F("4.1") and F(specs[-1]["stop"]) == F("4.34653")
    assert all(F(l["stop"]) == F(r["start"]) for l, r in zip(specs, specs[1:]))
    assert set(s["language"] for s in specs) == set(BANS)
    build(LEVELS/"check.cpp", "check")
    build(HERE/"cover.cpp", "cover")
    result = {}
    total = 0
    for lang in BANS:
        print("Checking", lang, file=sys.stderr)
        m, geometry = setup(lang)
        guard = ordinary(lang)
        proof = table(lang)
        reports = []
        for item in specs:
            if item["language"] == lang:
                print("Projecting", item["start"], item["stop"], file=sys.stderr)
                reports.append(project(item, m, proof, guard))
        total += sum(r["bands"] for r in reports)
        assert digest("levels") == proof["sha256"]
        result[lang] = dict(graph=GRAPHS[lang], audit=geometry, guard=guard,
                            proof=proof, projections=reports)
    return dict(tolerance=str(F(1, B)), bands=total, results=result)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(verify(), indent=2))
