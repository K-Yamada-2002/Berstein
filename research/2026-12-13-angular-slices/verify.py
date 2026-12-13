"""Recheck the Schecker table, both signs of both windows and the exact returns."""
import argparse
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

import returns as cover

HERE = Path(__file__).resolve().parent
BANDS = HERE.parent / "2026-12-13-moving-bands"
old = runpy.run_path(str(BANDS / "verify.py"))
run, integers, digest = (old[key] for key in ("run", "integers", "digest"))
REFERENCE = json.loads((BANDS / "verification.json").read_text())["table_sha256"]


def verify(table):
    assert sys.byteorder == "little" and old["U"] == cover.UNIT
    assert old["BANS"] == ",".join(cover.paired["old"]["BANS"])
    data = cover.verify()
    graph = old["geometry"]()
    rival = old["guards"]()["11/11"]
    assert cover.Q(rival) == cover.Q("4.19761")
    subprocess.run(["patch", "-s", "-o", "coupled.cpp", BANDS/"project.cpp"],
                   input=(HERE/"coupled.patch").read_bytes(), check=True)
    names = ["check", "coupled"]
    if table is None:
        names.append("find")
    for name in names:
        src = Path("coupled.cpp") if name == "coupled" else BANDS/(name+".cpp")
        run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
            "-I", old["SRC"], "-I", BANDS, src, "-o", name)
    if table is None:
        print("Regenerating finite precision levels", file=sys.stderr)
        table = Path("levels")
        levels = integers("./find", "graph.dat", "cuts2", "54", table)
        assert len(levels) >= 52 and table.stat().st_size == (len(levels)+1)*26**2*155*8
    else:
        assert digest(table) == REFERENCE
    fingerprint = digest(table)
    print("Rechecking all levels", file=sys.stderr)
    proof = json.loads(run("./check", "graph.dat", "cuts2", table))
    assert proof["failures"] == 0
    projections = []
    for k, (l, h, radius) in cover.WINDOWS.items():
        p = [cover.P-radius, cover.P+radius]
        Path("boxes").write_text("%d %d\n" % tuple(p))
        print("Projecting both signs at B = 10^%d" % k, file=sys.stderr)
        runs = integers("./coupled", "graph.dat", table, str(10**k), "boxes", "0",
                        str(l), str(h))
        assert [row[0] for row in runs] == [1, -1]
        assert all(len(row) == 7 and 0 < row[1] and 0 <= row[3] <= row[4] <= 52
                   for row in runs)
        projections.append(dict(exponent=k, angle=p, window=[l, h], runs=runs))
    assert digest(table) == fingerprint
    return dict(graph=graph, noncentral=rival, table_sha256=fingerprint,
                fixed_check=proof, returns=data, projections=projections)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE", None)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--levels", type=Path, help="reuse and recheck the recorded table")
    table = parser.parse_args().levels
    if table is not None:
        table = table.resolve(strict=True)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(verify(table), indent=2))
