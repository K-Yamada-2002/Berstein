"""Recheck the Schecker table, both signs of both windows and the exact returns."""
import argparse
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

import scale

HERE = Path(__file__).resolve().parent
BANDS = HERE.parent / "2026-12-13-moving-bands"
old = runpy.run_path(str(BANDS / "verify.py"))
run, integers, digest = (old[key] for key in ("run", "integers", "digest"))
REFERENCE = json.loads((BANDS / "verification.json").read_text())["table_sha256"]


def verify(table):
    assert sys.byteorder == "little" and old["U"] == scale.U
    assert old["BANS"] == ",".join(scale.old["BANS"])
    data = scale.verify()
    graph = old["geometry"]()
    rival = old["guards"]()["11/11"]
    assert scale.Q(rival) == scale.Q("4.19761")
    assert old["boxes"](0)["parameters"][-1] == list(scale.ANCHOR)
    Path("boxes").write_text("%d %d\n" % scale.ANCHOR)
    subprocess.run(["patch", "-s", "-o", "packet.cpp", BANDS/"project.cpp"],
                   input=(HERE/"project.patch").read_bytes(), check=True)
    names = ["check", "packet"]
    if table is None:
        names.append("find")
    for name in names:
        src = Path("packet.cpp") if name == "packet" else BANDS/(name+".cpp")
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
    for item in data:
        k = item["exponent"]
        print("Projecting both signs at B = 10^%d" % k, file=sys.stderr)
        runs = integers("./packet", "graph.dat", table, str(10**k), "boxes", "0",
                        *map(str, item["window"]))
        assert [row[0] for row in runs] == [1, -1]
        assert all(len(row) == 7 and 0 < row[1] and 0 <= row[3] <= row[4] <= 52
                   for row in runs)
        item["runs"] = runs
    assert digest(table) == fingerprint
    return dict(graph=graph, noncentral=rival, table_sha256=fingerprint,
                fixed_check=proof, angular_box=scale.ANCHOR, results=data)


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
