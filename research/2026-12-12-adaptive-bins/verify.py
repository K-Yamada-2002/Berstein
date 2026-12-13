"""Regenerate the graph and verify the frozen certificate in a temporary directory."""
import base64
import hashlib
import json
import lzma
import os
from fractions import Fraction
from pathlib import Path
import subprocess
import sys
import tempfile

import sharp
import unsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SRC = HERE.parent / "2026-11-29-evening-palindrome" / "src"
GUARD = HERE.parent / "2026-12-04-finite-guard"
BANS = "1313,3131,21312,31113121,12131113,21113121,12131112"
ENTRY, HIGH = "4357119437876/1000000000000", "437348/100000"
ROUND_GUARD = "4357119437877/1000000000000"
LOW = "4.357119437876171802"
GRAPH = "243a02308e74538a67191b8651050a888fc704b940f2587ba935b92c255b5a32"
MASK = "5e338a54e0e8fb5a148b8cb323462ed0937227a20dc3397fbb5150da1b38182a"


def unpack(meta):
    parts = sorted(HERE.glob("rows.xz.b64.part-*"))
    encoded = b"".join(f.read_bytes() for f in parts)
    table = lzma.decompress(base64.b64decode(b"".join(encoded.split()), validate=True))
    assert hashlib.sha256(table).hexdigest() == MASK
    Path("rows").write_bytes(table)
    n, width = len(meta["geometry"]), meta["width"]
    assert (n, width, meta["grid"]) == (56, 155, 64)
    assert len(table) == n*n*width*8
    # The BigInt auditor uses one byte per atom and the full V1 layout.
    # Store only the negative bins here. All roots are in that half.
    decode = [bytes((b >> i) & 1 for i in range(8)) for b in range(256)]
    record = 8*width
    with open("entry.bin", "wb") as out:
        for i in range(0, len(table), record):
            out.write(b"".join(decode[b] for b in table[i:i+record]))
            out.write(bytes(64*(width+1)))


def replay():
    if not __debug__:
        raise RuntimeError("Python assertion checks must be enabled")
    os.environ.pop("PYTHONOPTIMIZE", None)
    py = [sys.executable, "-B"]

    def run(*args):
        return subprocess.check_output(args, text=True)

    run(*py, ROOT/"scripts/check_upstream.py")
    run(*py, SRC/"generate-selective.py", "g-orig", BANS, "--memory", "2",
        "--depth", "4", "--spine", "10", "--grid", "64", "--width", "155",
        "--pitch", "509/500", "--shape-steps", "12")
    run(*py, SRC/"bands-atomic.py", "g-orig", "g-atom")
    run(*py, SRC/"add-balanced.py", "g-atom", "g", "3/2")
    assert hashlib.sha256(Path("g.dat").read_bytes()).hexdigest() == GRAPH
    meta = json.loads(Path("g.json").read_text())
    assert meta["forbidden"] == sorted(BANS.split(","))
    assert meta["pitch"] == "509/500"
    unpack(meta)
    chain = json.loads((HERE/"chain.json").read_text())["chain"]
    assert len(chain) == 19 and all(-155 <= r[5] < 0 for r in chain)
    Path("entry.json").write_text(json.dumps({"chain": [r[:8] for r in chain]}))
    geometry = json.loads(run(*py, SRC/"audit-input-unfolded.py", "g.dat", "g.json", "entry.json"))
    # Only relax the hardcoded type count. The input audit checks all 64 bands.
    script = (SRC/"audit-root-families.mjs").read_text()
    assert script.count("t===32") == 1
    Path("entry.mjs").write_text(script.replace("t===32", "t===64"))
    pairs = sorted({a+"/"+b for _, _, a, b, *_ in chain})
    entry = json.loads(run("node", "entry.mjs", "g.dat", "g.json", "entry.bin",
                           HERE/"chain.json", ENTRY, HIGH, ",".join(pairs)))
    assert entry["exact"] and entry["root_rows"] == len(chain)
    # Ensure strict overlap with the inward decimal of the previous record.
    assert geometry["concrete_chain_exact_shape"] == len(chain)
    sharp_report = sharp.check(BANS, pairs)
    assert Fraction(ENTRY)**2 < sharp.SQUARE < Fraction(LOW)**2 < Fraction(ROUND_GUARD)**2
    assert Fraction(LOW) < Fraction("4.373473184980353028") < Fraction(HIGH)
    guards = []
    for pair in pairs:
        args = [ROUND_GUARD, "28", pair, BANS]
        a = json.loads(run(*py, GUARD/"finite-guard.py", *args))
        b = json.loads(run("node", GUARD/"check-directed.mjs", *args))
        for report in a, b:
            assert report["passed"] and report["root"] == pair.split("/")
            assert len(report["near"]) == 56
        assert a["padding"]["pairs"] == 729 and a["padding"]["separator"] == 8
        guards.append(dict(root=pair, fraction_cases=a["bulk"]["cases"] +
                           sum(r["cases"] for r in a["near"]),
                           integer_cases=b["bulk"]["visits"] +
                           sum(r["visits"] for r in b["near"])))
    unsplit_report = unsplit.check()
    Path("cuts").write_text(run(*py, HERE/"cuts.py", "g.json", "4"))
    run(os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-I", SRC,
        HERE/"verify.cpp", "-o", "check")
    closure = json.loads(run("./check", "g.dat", "cuts", "rows"))
    assert closure["failures"] == 0 and closure["rows"] == 25277370
    return dict(verification_date="2026-12-12", lower_exact="6*sqrt(646)/35", upper="4.37348",
                lower_inward_decimal=LOW, sharp_guard=sharp_report,
                separate_rational_guard=ROUND_GUARD,
                graph_sha256=GRAPH, half_mask_sha256=MASK, geometry=geometry, entry=entry,
                guard_radius=28, padding_pairs=729, guard_checks=guards,
                unsplit_control=unsplit_report, closure=closure)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        print(json.dumps(replay(), indent=2))
