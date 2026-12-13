"""Derived from 2026-12-13-selective-pair/fixed.py for the nineteen bans."""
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


def unpack(n, w, here, mask):
    parts = sorted(here.glob("rows.xz.b64.part-*"))
    data = b"".join(b"".join(f.read_bytes().split()) for f in parts)
    rows = lzma.decompress(base64.b64decode(data, validate=True))
    assert len(rows) == n*n*w*8 and hashlib.sha256(rows).hexdigest() == mask
    Path("rows").write_bytes(rows)
    # Only negative bins are used for the physical entry.
    expand = [bytes((x >> j) & 1 for j in range(8)) for x in range(256)]
    with open("entry.bin", "wb") as stream:
        for start in range(0, len(rows), w*8):
            stream.write(b"".join(expand[x] for x in rows[start:start+w*8]))
            stream.write(bytes(64*(w+1)))


def replay(here, *, bans, graph, mask, states, entries, low, high, guard, ceiling,
           row_count, formula, inward, upper, dead=()):
    if not __debug__:
        raise RuntimeError("Enable assertion checks")
    os.environ.pop("PYTHONOPTIMIZE", None)
    py = sys.executable, "-B"

    def run(*args):
        return subprocess.check_output(args, text=True)

    run(*py, ROOT/"scripts/check_upstream.py")
    run(*py, SRC/"generate-selective.py", "orig", ",".join(bans), "--memory", "2",
        "--depth", "4", "--spine", "10", "--grid", "64", "--width", "155",
        "--pitch", "509/500", "--shape-steps", "12")
    run(*py, SRC/"bands-atomic.py", "orig", "atom")
    run(*py, SRC/"add-balanced.py", "atom", "graph", "3/2")
    assert hashlib.sha256(Path("graph.dat").read_bytes()).hexdigest() == graph
    meta = json.loads(Path("graph.json").read_text())
    n, w = len(meta["geometry"]), meta["width"]
    assert (n, w, meta["grid"], meta["pitch"]) == (states, 155, 64, "509/500")
    assert n*n*(2*w+1)*64 < 2**31
    assert len(bans) == 19 and meta["forbidden"] == sorted(bans)
    prefixes = {b[:i] for b in bans for i in range(len(b))}
    assert set(dead) <= prefixes
    assert set(meta["live_contexts"]) == prefixes - set(dead)
    for suffix in dead:
        assert all(any((suffix+d).endswith(b) for b in bans) for d in "123")
    unpack(n, w, here, mask)

    payload = json.loads((here/"chain.json").read_text())
    assert payload["guard_floor"] == low and payload["upper"] == high
    chain = payload["chain"]
    pairs = [r[2]+"/"+r[3] for r in chain]
    assert pairs == entries
    assert all(-155 <= r[5] < 0 for r in chain)
    Path("entry.json").write_text(json.dumps({"chain": [r[:8] for r in chain]}))
    geometry = json.loads(run(*py, SRC/"audit-input-unfolded.py",
                              "graph.dat", "graph.json", "entry.json"))
    assert geometry["concrete_chain_exact_shape"] == len(chain)
    old = (SRC/"audit-root-families.mjs").read_text()
    assert old.count("t===32") == 1
    Path("entry.mjs").write_text(old.replace("t===32", "t===64"))
    entry = json.loads(run("node", "entry.mjs", "graph.dat", "graph.json", "entry.bin",
                           here/"chain.json", low, high, ",".join(pairs)))
    assert entry["exact"] and entry["root_rows"] == len(chain)

    windows = guard(pairs)
    assert Q(inward) < Q(ceiling)
    # Only the padding loop needs live states. Keep all prefixes in
    # suffix lookup, and leave both window enumerations unchanged.
    finite = GUARD/"finite-guard.py"
    if dead:
        source = finite.read_text()
        for old, new in [
            ("for s in sorted(states)}", "for s in sorted(states) if s not in "+repr(dead)+"}"),
            ("for a in states for b in states)", "for a in pads for b in pads)"),
            ("pairs=len(states)**2", "pairs=len(pads)**2")
        ]:
            assert source.count(old) == 1
            source = source.replace(old, new)
        finite = Path("finite.py")
        finite.write_text(source)
    checks = []
    for pair in pairs:
        args = (ceiling, "20", pair, ",".join(bans))
        frac = json.loads(run(*py, finite, *args))
        directed = json.loads(run("node", GUARD/"check-directed.mjs", *args))
        for report in frac, directed:
            assert report["passed"] and len(report["near"]) == 40
            assert report["root"] == pair.split("/")
        padding = frac["padding"]
        assert padding["pairs"] == len(meta["live_contexts"])**2
        assert padding["separator"] == max(map(len, bans))
        pads = padding["pads"]
        assert set(pads) == set(meta["live_contexts"])
        sep = "2"*padding["separator"]
        assert all(set(b) != {"2"} for b in bans)
        for x in pads:
            assert set(pads[x]) <= set("123")
            for y in pads:
                join = x+pads[x]+sep+(y+pads[y])[::-1]
                assert all(b not in join for b in bans)
        checks.append(dict(root=pair, fraction_cases=frac["bulk"]["cases"] +
                           sum(r["cases"] for r in frac["near"]),
                           integer_cases=directed["bulk"]["visits"] +
                           sum(r["visits"] for r in directed["near"])))

    Path("cuts").write_text(run(*py, CHECKER/"cuts.py", "graph.json", "16"))
    # Error messages are all string literals. Defer string allocation until failure.
    source = (SRC/"audit-closure.cpp").read_text()
    arg = "bool condition, const std::string& message"
    assert source.count(arg) == 1
    Path("audit-closure.cpp").write_text(source.replace(arg, "bool condition, const char* message"))
    # Raise the state-count guard in the temporary copy.
    fixed = (CHECKER/"verify.cpp").read_text()
    assert fixed.count("n <= 100") == 1
    Path("check.cpp").write_text(fixed.replace("n <= 100", f"n <= {states}"))
    run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", SRC, "check.cpp", "-o", "check")
    closure = json.loads(run("./check", "graph.dat", "cuts", "rows"))
    assert closure["failures"] == 0 and closure["rows"] == row_count
    assert Q(upper) == Q(high) == Q(entry["interval"][1])
    return dict(date="2026-12-13", lower_exact=formula,
                lower_inward_decimal=inward, upper=upper, bans=bans, graph_sha256=graph,
                half_mask_sha256=mask, geometry=geometry, entry=entry, sharp_guard=windows,
                weaker_guard=ceiling, radius=20, padding=padding, closure=closure,
                guard_checks=checks)


def check(here, **params):
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(replay(here, **params), indent=2))
