"""Check the 13-ban extension. Derived from the selective certificate of #67."""
import base64
from fractions import Fraction as Q
import hashlib
import json
import lzma
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import quarter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SRC = HERE.parent / "2026-11-29-evening-palindrome" / "src"
CHECKER = HERE.parent / "2026-12-12-adaptive-bins"
GUARD = HERE.parent / "2026-12-04-finite-guard"
sys.path.insert(0, str(HERE.parent / "2026-12-12-period12"))
import selective

BANS = selective.BANS + ["31113122", "22131113"]
ROOT_PAIR = "12112/11123"
ENTRY, HIGH = "5437050239033/1250000000000", "435071/100000"
INWARD = "4.349640191226409210"
GRAPH = "b165a42c26d9616c2cd94feb5f40cc2d13331691f03a783c8ed9c09613287fc3"
MASK = "019bbbc052bca48c695cae5459cc2eab1f12c43f3063e7587e2dbefcefeafe34"


def sharp_guard():
    # Pairs stand for a + b sqrt(10). The two prefixes lead into the same 2313 cycle.
    stems = ("1111", "12131111")
    t = Q(-5, 3), Q(2, 3)
    assert selective.PERIOD == "2313" and selective.prepend("2313", t) == t
    assert 10*t[1]**2 > t[0]**2
    (x, u), (y, v) = [selective.prepend(w, t) for w in stems]
    a, b = 3+x+y, u+v
    assert (a, b) == (Q(618245, 140430), -Q(2348, 140430))
    low = Q("4.349640191226409209")
    assert Q(ENTRY) < low < Q(INWARD) < a and b < 0
    assert (a-Q(INWARD))**2 < 10*b*b < (a-low)**2
    assert Q(INWARD) < Q("4.350706794163905829") < Q(HIGH)
    return selective.verify_guard([ROOT_PAIR], BANS, stems, low, 13)


def unpack(n, w):
    parts = sorted(HERE.glob("rows.xz.b64.part-*"))
    data = b"".join(b"".join(f.read_bytes().split()) for f in parts)
    rows = lzma.decompress(base64.b64decode(data, validate=True))
    assert len(rows) == n*n*w*8 and hashlib.sha256(rows).hexdigest() == MASK
    Path("rows").write_bytes(rows)
    # Only negative bins are used for the physical entry.
    expand = [bytes((x >> j) & 1 for j in range(8)) for x in range(256)]
    with open("entry.bin", "wb") as stream:
        for start in range(0, len(rows), w*8):
            stream.write(b"".join(expand[x] for x in rows[start:start+w*8]))
            stream.write(bytes(64*(w+1)))


def replay():
    if not __debug__:
        raise RuntimeError("Enable assertion checks")
    os.environ.pop("PYTHONOPTIMIZE", None)
    py = sys.executable, "-B"

    def run(*args):
        return subprocess.check_output(args, text=True)

    run(*py, ROOT/"scripts/check_upstream.py")
    run(*py, SRC/"generate-selective.py", "orig", ",".join(BANS), "--memory", "2",
        "--depth", "4", "--spine", "10", "--grid", "64", "--width", "155",
        "--pitch", "509/500", "--shape-steps", "12")
    run(*py, SRC/"bands-atomic.py", "orig", "atom")
    run(*py, SRC/"add-balanced.py", "atom", "graph", "3/2")
    assert hashlib.sha256(Path("graph.dat").read_bytes()).hexdigest() == GRAPH
    meta = json.loads(Path("graph.json").read_text())
    n, w = len(meta["geometry"]), meta["width"]
    assert (n, w, meta["grid"], meta["pitch"]) == (106, 155, 64, "509/500")
    assert n*n*(2*w+1)*64 < 2**31
    assert len(BANS) == 13 and meta["forbidden"] == sorted(BANS)
    assert set(meta["live_contexts"]) == {b[:i] for b in BANS for i in range(len(b))}
    unpack(n, w)
    contrast = quarter.check()

    payload = json.loads((HERE/"chain.json").read_text())
    assert payload["guard_floor"] == ENTRY and payload["upper"] == HIGH
    assert payload["chain"] == [[ENTRY, HIGH, "12112", "11123", 1666, -39, 5, 33167493, 62]]
    Path("entry.json").write_text(json.dumps({"chain": [payload["chain"][0][:8]]}))
    geometry = json.loads(run(*py, SRC/"audit-input-unfolded.py",
                              "graph.dat", "graph.json", "entry.json"))
    assert geometry["concrete_chain_exact_shape"] == 1
    old = (SRC/"audit-root-families.mjs").read_text()
    assert old.count("t===32") == 1
    Path("entry.mjs").write_text(old.replace("t===32", "t===64"))
    entry = json.loads(run("node", "entry.mjs", "graph.dat", "graph.json", "entry.bin",
                           HERE/"chain.json", ENTRY, HIGH, ROOT_PAIR))
    assert entry["exact"] and entry["root_rows"] == 1

    windows = sharp_guard()
    ceiling = "434964019123/100000000000"
    args = (ceiling, "18", ROOT_PAIR, ",".join(BANS))
    frac = json.loads(run(*py, GUARD/"finite-guard.py", *args))
    directed = json.loads(run("node", GUARD/"check-directed.mjs", *args))
    for report in frac, directed:
        assert report["passed"] and len(report["near"]) == 36
        assert report["root"] == ROOT_PAIR.split("/")
    padding = frac["padding"]
    assert padding["pairs"] == 3025 and padding["separator"] == 10
    assert set(padding["pads"]) == set(meta["live_contexts"])

    Path("cuts").write_text(run(*py, CHECKER/"cuts.py", "graph.json", "8"))
    # Only raise the side-state allocation guard in a temporary source copy.
    fixed = (CHECKER/"verify.cpp").read_text()
    assert fixed.count("n <= 100") == 1
    Path("check.cpp").write_text(fixed.replace("n <= 100", "n <= 120"))
    run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", SRC, "check.cpp", "-o", "check")
    closure = json.loads(run("./check", "graph.dat", "cuts", "rows"))
    assert closure["failures"] == 0 and closure["rows"] == 86287631
    return dict(date="2026-12-12", lower_exact="(618245-2348*sqrt(10))/140430",
                lower_inward_decimal=INWARD, upper="4.35071", bans=BANS, graph_sha256=GRAPH,
                half_mask_sha256=MASK, geometry=geometry, entry=entry, sharp_guard=windows,
                weaker_guard=ceiling, radius=18, padding=padding, closure=closure,
                quarter_check=contrast)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(replay(), indent=2))
