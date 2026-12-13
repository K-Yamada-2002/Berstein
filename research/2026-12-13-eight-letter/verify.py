"""Verify the eight-letter cut. Derived from the #69 replay."""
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

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SRC = HERE.parent / "2026-11-29-evening-palindrome" / "src"
CHECKER = HERE.parent / "2026-12-12-adaptive-bins"
GUARD = HERE.parent / "2026-12-04-finite-guard"
sys.path.insert(0, str(HERE.parent / "2026-12-12-period12"))
import selective

BANS = ("1313,3131,21312,31113121,12131113,21113121,12131112,"
        "11131213,31213111,1111131212,2121311111,31113122,22131113").split(",")
ENTRY, HIGH = "43467793644087/10000000000000", "86993/20000"
INWARD = "4.346779364408751623"
GRAPH = "84d9dc7579b9f81928cccf2f57313a48b6d987a80fed6a67d29cb0cb43d57a0d"
MASK = "a145fa29ee2930ada095aa4e52a168613f1adff64e62e74998d23104404293af"


def sharp_guard(pairs):
    # Pairs stand for a + b sqrt(10). The two prefixes lead into the same 2313 cycle.
    stems = ("11111312111312", "12111312")
    t = Q(-5, 3), Q(2, 3)
    assert selective.PERIOD == "2313" and selective.prepend("2313", t) == t
    assert 10*t[1]**2 > t[0]**2
    (x, u), (y, v) = [selective.prepend(w, t) for w in stems]
    a, b = 3+x+y, u+v
    assert (a, b) == (Q(3273597228725, 753064688289), -Q(60456932, 753064688289))
    low = Q("4.346779364408751622")
    assert Q(ENTRY) < low < Q(INWARD) < a and b < 0
    assert (a-Q(INWARD))**2 < 10*b*b < (a-low)**2
    assert Q(INWARD) < Q("4.349640191226409210") < Q(HIGH)
    return selective.verify_guard(pairs, BANS, stems, low, 15)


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
    assert (n, w, meta["grid"], meta["pitch"]) == (110, 155, 64, "509/500")
    assert n*n*(2*w+1)*64 < 2**31
    assert len(BANS) == 13 and meta["forbidden"] == sorted(BANS)
    assert set(meta["live_contexts"]) == {b[:i] for b in BANS for i in range(len(b))}
    unpack(n, w)

    payload = json.loads((HERE/"chain.json").read_text())
    assert payload["guard_floor"] == ENTRY and payload["upper"] == HIGH
    chain = payload["chain"]
    pairs = [r[2]+"/"+r[3] for r in chain]
    assert pairs == ["111112/12123", "11112/12132", "1111111/12123", "111121/12132"]
    assert all(-155 <= r[5] < 0 for r in chain)
    Path("entry.json").write_text(json.dumps({"chain": [r[:8] for r in chain]}))
    geometry = json.loads(run(*py, SRC/"audit-input-unfolded.py",
                              "graph.dat", "graph.json", "entry.json"))
    assert geometry["concrete_chain_exact_shape"] == len(chain)
    old = (SRC/"audit-root-families.mjs").read_text()
    assert old.count("t===32") == 1
    Path("entry.mjs").write_text(old.replace("t===32", "t===64"))
    entry = json.loads(run("node", "entry.mjs", "graph.dat", "graph.json", "entry.bin",
                           HERE/"chain.json", ENTRY, HIGH, ",".join(pairs)))
    assert entry["exact"] and entry["root_rows"] == len(chain)

    windows = sharp_guard(pairs)
    ceiling = "434677936441/100000000000"
    assert Q(INWARD) < Q(ceiling)
    checks = []
    for pair in pairs:
        args = (ceiling, "20", pair, ",".join(BANS))
        frac = json.loads(run(*py, GUARD/"finite-guard.py", *args))
        directed = json.loads(run("node", GUARD/"check-directed.mjs", *args))
        for report in frac, directed:
            assert report["passed"] and len(report["near"]) == 40
            assert report["root"] == pair.split("/")
        padding = frac["padding"]
        assert padding["pairs"] == 3249 and padding["separator"] == 10
        assert set(padding["pads"]) == set(meta["live_contexts"])
        checks.append(dict(root=pair, fraction_cases=frac["bulk"]["cases"] +
                           sum(r["cases"] for r in frac["near"]),
                           integer_cases=directed["bulk"]["visits"] +
                           sum(r["visits"] for r in directed["near"])))

    Path("cuts").write_text(run(*py, CHECKER/"cuts.py", "graph.json", "8"))
    # Only raise the side-state allocation guard in a temporary source copy.
    fixed = (CHECKER/"verify.cpp").read_text()
    assert fixed.count("n <= 100") == 1
    Path("check.cpp").write_text(fixed.replace("n <= 100", "n <= 120"))
    run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", SRC, "check.cpp", "-o", "check")
    closure = json.loads(run("./check", "graph.dat", "cuts", "rows"))
    assert closure["failures"] == 0 and closure["rows"] == 93944882
    return dict(date="2026-12-13", lower_exact="(3273597228725-60456932*sqrt(10))/753064688289",
                lower_inward_decimal=INWARD, upper="4.34965", bans=BANS, graph_sha256=GRAPH,
                half_mask_sha256=MASK, geometry=geometry, entry=entry, sharp_guard=windows,
                weaker_guard=ceiling, radius=20, padding=padding, closure=closure,
                guard_checks=checks)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(replay(), indent=2))
