"""Verify the 11-digit palindrome. Derived from the #71 replay."""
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
        "11131213,31213111,1111131212,2121311111,31113122,22131113,21311111312").split(",")
ENTRY, HIGH = "21733542541017/5000000000000", "434677/100000"
INWARD = "4.346708508203433409"
GRAPH = "2fb7112dce81e66ce9e90495d4afbb969e7597150ec32ef0f47d5f351574746d"
MASK = "5dba8b63aa847a7e256639b7344b51f409c8f41eeac49b6cc5031b8c3b663384"


def sharp_guard(pairs):
    # Pairs stand for a + b sqrt(10). The two prefixes lead into the same 2313 cycle.
    stems = ("1111131113123313", "12111312")
    t = Q(-5, 3), Q(2, 3)
    assert selective.PERIOD == "2313" and selective.prepend("2313", t) == t
    assert 10*t[1]**2 > t[0]**2
    (x, u), (y, v) = [selective.prepend(w, t) for w in stems]
    a, b = 3+x+y, u+v
    assert (a, b) == (Q(211500098518, 48654688372), -Q(3905605, 48654688372))
    low = Q("4.346708508203433408")
    assert Q(ENTRY) < low < Q(INWARD) < a and b < 0
    assert (a-Q(INWARD))**2 < 10*b*b < (a-low)**2
    assert Q(INWARD) < Q("4.346766155661440371") < Q(HIGH)
    # Ten previous digits determine legality for the new palindrome.
    def legal(word):
        return all(w not in word for w in BANS)

    period = selective.PERIOD
    radius, memory = 17, max(map(len, BANS))-1
    assert memory == 10 and set(BANS) == {w[::-1] for w in BANS}
    assert all(selective.TAIL[0] <= 1/(d+t) <= selective.TAIL[1]
               for d in (1, 2, 3) for t in selective.TAIL)
    assert 2+2*selective.TAIL[1] < low
    assert selective.cylinder("1")[0] > selective.cylinder("2")[1]
    assert selective.cylinder("2")[0] > selective.cylinder("3")[1]
    left, right = samples = [stem+period*7 for stem in stems]
    assert legal(left[::-1]+"3"+right)
    for stem, word in zip(stems, samples):
        stop = max(radius, len(stem)+memory)+len(period)
        assert len(word) >= max(stop, len(stem)+len(period)+radius)
        for i in range(radius, stop):
            order = "123" if i % 2 == 0 else "321"
            assert next(d for d in order if legal(word[:i]+d)) == word[i]
    return selective.check_windows(legal, pairs, left, right, low**2, radius)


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
    assert (n, w, meta["grid"], meta["pitch"]) == (122, 155, 64, "509/500")
    assert n*n*(2*w+1)*64 < 2**31
    assert len(BANS) == 14 and meta["forbidden"] == sorted(BANS)
    assert set(meta["live_contexts"]) == {b[:i] for b in BANS for i in range(len(b))}
    unpack(n, w)

    payload = json.loads((HERE/"chain.json").read_text())
    assert payload["guard_floor"] == ENTRY and payload["upper"] == HIGH
    chain = payload["chain"]
    pairs = [r[2]+"/"+r[3] for r in chain]
    assert pairs == ["1222/11132"]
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
    ceiling = "4346708508204/1000000000000"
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
        assert padding["pairs"] == 3969 and padding["separator"] == 11
        assert set(padding["pads"]) == set(meta["live_contexts"])
        checks.append(dict(root=pair, fraction_cases=frac["bulk"]["cases"] +
                           sum(r["cases"] for r in frac["near"]),
                           integer_cases=directed["bulk"]["visits"] +
                           sum(r["visits"] for r in directed["near"])))

    Path("cuts").write_text(run(*py, CHECKER/"cuts.py", "graph.json", "8"))
    # Only raise the side-state allocation guard in a temporary source copy.
    fixed = (CHECKER/"verify.cpp").read_text()
    assert fixed.count("n <= 100") == 1
    Path("check.cpp").write_text(fixed.replace("n <= 100", "n <= 122"))
    run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", SRC, "check.cpp", "-o", "check")
    closure = json.loads(run("./check", "graph.dat", "cuts", "rows"))
    assert closure["failures"] == 0 and closure["rows"] == 116050309
    upper = "4.34677"
    assert Q(upper) == Q(HIGH) == Q(entry["interval"][1])
    return dict(date="2026-12-13", lower_exact="(211500098518-3905605*sqrt(10))/48654688372",
                lower_inward_decimal=INWARD, upper=upper, bans=BANS, graph_sha256=GRAPH,
                half_mask_sha256=MASK, geometry=geometry, entry=entry, sharp_guard=windows,
                weaker_guard=ceiling, radius=20, padding=padding, closure=closure,
                guard_checks=checks)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(replay(), indent=2))
