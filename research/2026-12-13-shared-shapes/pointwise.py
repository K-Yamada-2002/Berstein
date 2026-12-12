"""Necessary conditions only, with true child ratios at sampled placements."""
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
from verify import HERE, LEVELS, build, matrix, run

NEAR = LEVELS.parent/"2026-12-12-period12"/"near"


def replay():
    geometry = runpy.run_path(str(LEVELS/"verify.py"))["geometry"]()
    meta = json.loads(Path("graph.json").read_text())
    keys = meta["geometry"]
    assert meta["ext"][0] == "" and len(keys) == 26
    # Check equality of the rational shape intervals of opposite states.
    audit = Path("audit.py").read_text()
    line = " def state_shape(k):return shapes[k]"
    assert audit.count(line) == 1
    Path("opposite.py").write_text(audit.replace(line, line+"""
 for context,sign,last_two in keys:
  assert shapes[context,sign,last_two] == shapes[context,1-sign,last_two]"""))
    assert json.loads(run(sys.executable, "-B", "opposite.py", "graph.dat", "graph.json")) == geometry["audit"]
    mirror = [keys.index([s, 1-p, v]) for s, p, v in keys]
    assert all(mirror[j] == i for i, j in enumerate(mirror))
    inputs = [f"{c} {d}" for _, _, c, d in map(matrix, meta["ext"])]
    inputs.append(" ".join(map(str, mirror)))
    subprocess.run(["patch", "-s", "-o", "pointwise.cpp", NEAR/"sieve.cpp"],
                   input=(HERE/"pointwise.patch").read_bytes(), check=True)
    build("pointwise.cpp", "pointwise")
    result = {"graph": geometry, "opposite": mirror}
    for flag, case in (("0", "direct"), ("1", "either")):
        log = run("./pointwise", "graph.dat", "cuts8", "58", flag, input="\n".join(inputs)+"\n")
        steps = [list(map(int, line.split())) for line in log.splitlines()]
        assert steps[-1][1] == 0
        result[case] = steps
    return result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(replay(), indent=2))
