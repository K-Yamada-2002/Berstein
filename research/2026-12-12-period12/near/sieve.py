"""Test a necessary condition with rotating points in each shape and ratio box."""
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
SRC = HERE.parents[1] / "2026-11-29-evening-palindrome" / "src"
BASE = HERE.parents[1] / "2026-12-12-adaptive-bins"
CONTROL = "1313,3131,21312,31113121,12131113,21113121,12131112"
CASES = {
    CONTROL: "243a02308e74538a67191b8651050a888fc704b940f2587ba935b92c255b5a32",
    "131,32313,31323": "f1e686bd3391a1b77b11ec8a8c14e537dabc5adae259c634744572c0659179c0",
    "131": "63ece1a8f6662935fb6ae10f4bfa86a85ad51ad8768b5ffb3c778075810e000d",
}


def run(*cmd):
    return subprocess.check_output(cmd, text=True)


def test(bans, digest):
    py = [sys.executable, "-B"]
    run(*py, SRC/"generate-selective.py", "raw", bans, "--memory", "2",
        "--depth", "4", "--spine", "10", "--grid", "64", "--width", "155",
        "--pitch", "509/500", "--shape-steps", "12")
    run(*py, SRC/"bands-atomic.py", "raw", "atoms")
    run(*py, SRC/"add-balanced.py", "atoms", "graph", "3/2")
    assert hashlib.sha256(Path("graph.dat").read_bytes()).hexdigest() == digest
    meta = json.loads(Path("graph.json").read_text())
    assert meta["forbidden"] == sorted(bans.split(","))
    assert meta["pitch"] == "509/500" and meta["width"] == 155
    geometry = json.loads(run(*py, SRC/"audit-input-unfolded.py", "graph.dat", "graph.json"))
    Path("cuts").write_text(run(*py, BASE/"cuts.py", "graph.json", "8"))
    args = ["./sieve", "graph.dat", "cuts"]
    if bans == CONTROL:
        data = b"".join(p.read_bytes() for p in sorted(BASE.glob("rows.xz.b64.part-*")))
        mask = lzma.decompress(base64.b64decode(data))
        assert hashlib.sha256(mask).hexdigest() == (
            "5e338a54e0e8fb5a148b8cb323462ed0937227a20dc3397fbb5150da1b38182a")
        Path("rows").write_bytes(mask)
        args.extend(["1", "rows"])
    else:
        args.append("32")
    rounds = []
    with subprocess.Popen(args, stdout=subprocess.PIPE, text=True) as proc:
        for line in proc.stdout:
            rounds.append(list(map(int, line.split())))
            print(bans, *rounds[-1], file=sys.stderr, flush=True)
        assert proc.wait() == 0
    assert rounds[-1][1] == (25277370 if bans == CONTROL else 0)
    return dict(bans=bans, control=bans == CONTROL, graph_sha256=digest,
                geometry=geometry, rounds=rounds)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    os.environ.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", SRC,
                        HERE/"sieve.cpp", "-o", "sieve"], check=True)
        print(json.dumps([test(*case) for case in CASES.items()], indent=2))
