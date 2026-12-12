"""Replay the doubled-grid necessary test and the positive control."""
import base64
import hashlib
import json
import lzma
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "2026-11-29-evening-palindrome" / "src"
BASE = HERE.parent / "2026-12-12-adaptive-bins"
NEAR = HERE.parent / "2026-12-12-period12" / "near"
BANS = "131,32313,31323"
CONTROL = "1313,3131,21312,31113121,12131113,21113121,12131112"


def run(*cmd):
    return subprocess.check_output(cmd, text=True)


def lift_control():
    # Each adopted atom and each ratio bin become two consecutive cells.
    data = b"".join(p.read_bytes() for p in sorted(BASE.glob("rows.xz.b64.part-*")))
    rows = lzma.decompress(base64.b64decode(data))
    assert hashlib.sha256(rows).hexdigest() == (
        "5e338a54e0e8fb5a148b8cb323462ed0937227a20dc3397fbb5150da1b38182a")
    assert len(rows) == 56**2*155*8
    spread = [sum(3 << (2*i) for i in range(8) if (v >> i) & 1).to_bytes(2, "little")
              for v in range(256)]
    with open("control", "wb") as out:
        for i in range(0, len(rows), 8):
            out.write(b"".join(spread[v] for v in rows[i:i+8])*2)


def verify(bans):
    py = sys.executable, "-B"
    run(*py, SRC/"generate-selective.py", "raw", bans, "--memory", "2", "--depth", "4",
        "--spine", "10", "--grid", "128", "--width", "155", "--pitch", "509/500",
        "--shape-steps", "12")
    run(*py, "atoms.py", "raw", "atoms")
    run(*py, SRC/"add-balanced.py", "atoms", "graph", "3/2")
    sha = hashlib.sha256(Path("graph.dat").read_bytes()).hexdigest()
    meta = json.loads(Path("graph.json").read_text())
    assert meta["forbidden"] == sorted(bans.split(","))
    assert meta["grid"] == 128 and meta["width"] == 155 and meta["pitch"] == "509/500"
    report = json.loads(run(*py, SRC/"audit-input-unfolded.py", "graph.dat", "graph.json"))
    Path("cuts").write_text(run(*py, BASE/"cuts.py", "graph.json", "16"))
    args = ["./half", "graph.dat", "cuts"]
    if bans == CONTROL:
        lift_control()
        args.extend(("1", "control"))
    else:
        assert sha == "42c58cc93ae4aac8d9c06991f9eb4a175e0a42e76e7fb62b9a933313479f7398"
        args.append("44")
    sweeps = []
    with subprocess.Popen(args, stdout=subprocess.PIPE, text=True) as proc:
        for line in proc.stdout:
            sweeps.append(list(map(int, line.split())))
            print(bans, *sweeps[-1], file=sys.stderr, flush=True)
        assert proc.wait() == 0
    if bans == CONTROL:
        assert sweeps == [[1, 4*25277370]]
    else:
        assert sweeps[-2:] == [[30, 292], [31, 0]]
    return dict(bans=bans, graph_sha256=sha, geometry=report, sweeps=sweeps)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        old = (SRC/"bands-atomic.py").read_text()
        assert old.count("len(K)<=65") == 1
        Path("atoms.py").write_text(old.replace("len(K)<=65", "len(K)<=129"))
        subprocess.run(["patch", "-s", "-o", "half.cpp", NEAR/"sieve.cpp"],
                       input=(HERE/"half.patch").read_bytes(), check=True)
        run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", SRC,
            "half.cpp", "-o", "half")
        print(json.dumps([verify(CONTROL), verify(BANS)], indent=2))
