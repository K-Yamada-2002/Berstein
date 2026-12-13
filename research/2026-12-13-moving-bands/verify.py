"""Regenerate the approximation table, check its levels and project at three centers."""
from fractions import Fraction as F
import hashlib
import json
from math import ceil, floor
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "2026-11-29-evening-palindrome" / "src"
BASE = HERE.parent / "2026-12-12-adaptive-bins"
NEAR = HERE.parent / "2026-12-12-period12" / "near"
GUARD = HERE.parent / "2026-12-04-finite-guard"
BANS = "131,32313,31323"
GRAPH = "graph.dat"
PY = (sys.executable, "-B")
U = 2**48
RETURNS = runpy.run_path(str(NEAR / "verify.py"))


def run(*cmd):
    return subprocess.check_output(cmd, text=True)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def build():
    subprocess.run(["patch", "-s", "-o", "flex.cpp", NEAR / "sieve.cpp"],
                   input=(HERE / "flex.patch").read_bytes(), check=True)
    for name in ("find", "check", "project", "flex"):
        source = Path("flex.cpp") if name == "flex" else HERE / (name + ".cpp")
        run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", SRC,
            source, "-o", name)


def geometry():
    run(*PY, SRC/"generate-selective.py", "raw", BANS, "--memory", "2",
        "--depth", "4", "--spine", "10", "--grid", "64", "--width", "155",
        "--pitch", "509/500", "--shape-steps", "12")
    run(*PY, SRC/"bands-atomic.py", "raw", "atoms")
    run(*PY, SRC/"add-balanced.py", "atoms", "graph", "3/2")
    assert digest(GRAPH) == "f1e686bd3391a1b77b11ec8a8c14e537dabc5adae259c634744572c0659179c0"
    m = json.loads(Path("graph.json").read_text())
    assert m["forbidden"] == sorted(BANS.split(","))
    assert m["pitch"] == "509/500" and m["width"] == 155 and m["grid"] == 64
    assert m["ext"][:4] == ["", "1", "2", "3"]
    assert m["geometry"][4] == ["1", 0, "11"] and m["geometry"][0] == ["", 0, "12"]
    assert not m.get("fold") and not m.get("actual_moves")
    # Require tight outward rounding, so one unit inward suffices for the roots.
    audit = (SRC / "audit-input-unfolded.py").read_text()
    line = "  Ri=state_shape(k);enclose(box(I),Ri)"
    assert audit.count(line) == 1
    Path("audit.py").write_text(audit.replace(line, """  Ri=state_shape(k)
  R=box(I)
  assert 0 <= Ri[0]-R[0] < F(1,U) and 0 <= R[1]-Ri[1] < F(1,U)"""))
    result = json.loads(run(*PY, "audit.py", GRAPH, "graph.json"))
    assert result["states"] == 26 and result["pairs"] == 14783
    for p in ("2", "8"):
        Path("cuts"+p).write_text(run(*PY, BASE/"cuts.py", "graph.json", p))
    return dict(sha256=digest(GRAPH), audit=result)


def guards():
    checks = {}
    for root, bound in (("11/11", F("4.19761")), ("11/12", F("4.2164"))):
        for cmd in ((*PY, GUARD/"finite-guard.py"), ("node", GUARD/"check-directed.mjs")):
            report = json.loads(run(*cmd, str(bound), "12", root, BANS))
            assert report["passed"] and report["root"] == root.split("/")
            assert set(report["bans"]) == set(BANS.split(","))
            assert F(report["threshold"]) == bound and report["radius"] == 12
            assert {v["position"] for v in report["near"]} == set(range(-12, 13)) - {0}
        checks[root] = str(bound)
    return checks


def boxes(i):
    mat, adj, mul = (RETURNS[name] for name in ("matrix", "adj", "compose"))
    s, v, left, right, _, _ = RETURNS["CASES"][i]
    assert s == (F(6, 5), F(5, 4), F(9, 7))[i]
    u = "11"
    assert v == ("1" if i == 2 else "11")
    assert mat(u) == (1, 1, 1, 2) and mat("12") == (1, 2, 1, 3)
    assert set(left + right) == {"1", "2"} and left.endswith("2") and right.endswith("1")
    assert i != 2 or right.startswith("2")
    reflection = (-s.denominator, s.numerator, 0, s.denominator)
    t = mul(adj(mat(v)), mul(reflection, mat(u)))
    assert mul(t, mat(left)) == mul(mat(right), t)
    a, b, c, d = mul(mat(u), mul(mat(left), adj(mat(u))))
    assert abs(a*d-b*c) == 1 and 1 < d-b*F(1, 2) <= d
    assert d*d+1 == (170, 442, 362)[i]

    def step(p):
        return (a*p-c)/(d-b*p)

    p = F(0)
    ranges = []
    for _ in range(7):
        ranges.append([floor(U*p), ceil(U*p)])
        p = step(p)
    lo, hi = floor(U*p)-2, ceil(U*p)+2
    assert all(F(lo, U) <= step(x) <= F(hi, U) for x in (F(lo, U), F(hi, U)))
    ranges.append([lo, hi])
    assert all(0 <= l <= h <= U//2 for l, h in ranges)
    Path("boxes").write_text("".join(f"{l} {h}\n" for l, h in ranges))
    return dict(center=str(3+s), root="11/12" if i == 2 else "11/11",
                insertions=[left, right], matrix=[a, b, c, d], parameters=ranges)


def integers(*args):
    return [list(map(int, row.split())) for row in run(*args).splitlines()]


def verify():
    assert sys.byteorder == "little"
    build()
    graph = geometry()
    rival = guards()
    print("Finding finite levels", file=sys.stderr)
    levels = integers("./find", GRAPH, "cuts2", "54", "levels")
    assert len(levels) >= 52 and Path("levels").stat().st_size == (len(levels)+1)*26**2*155*8
    fingerprint = digest("levels")
    print("Rechecking the fixed table", file=sys.stderr)
    proof = json.loads(run("./check", GRAPH, "cuts2", "levels"))
    assert proof["failures"] == 0
    roots = []
    for i, B in enumerate((10**9, 10**8, 10**8)):
        r = boxes(i)
        assert F(rival[r["root"]]) < F(r["center"])-F("0.0011")
        print("Projecting", r["center"], file=sys.stderr)
        pieces = integers("./project", GRAPH, "levels", str(B), "boxes", str(i))
        assert [row[0] for row in pieces] == [1, -1]*8
        assert all(len(row) == 7 and row[1] > 0 for row in pieces)
        roots.append(dict(**r, divisor=B, bands=sum(row[1] for row in pieces), runs=pieces))
    assert digest("levels") == fingerprint
    print("Testing the zero-error rule", file=sys.stderr)
    sieved = integers("./flex", GRAPH, "cuts8", "55", "1")
    assert sieved[-1][1] == 0
    return dict(graph=graph, guards=rival, levels=levels, table_sha256=fingerprint,
                fixed_check=proof, projections=roots, flexible_sieve=sieved)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(verify(), indent=2))
