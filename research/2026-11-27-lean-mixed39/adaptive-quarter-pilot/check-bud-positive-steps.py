"""Recheck a pinned Bud table with every zero-digit donor disabled.

Run with the repository root of the pinned width implementation as argument.
This is a C++ fixed-table replay, not a Lean proof.
"""
import argparse
from hashlib import sha256
import importlib
import json
import lzma
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    args = parser.parse_args()
    w = (args.repository / "research" / "2026-12-20-width").resolve()
    sys.path.insert(0, str(w))
    chart = importlib.import_module("chart")
    cfg = json.loads((w/"bud.json").read_text())
    c = chart.Chart(tuple(cfg["bans"]),cfg["width"],cfg["grid"],cfg["scale"],
                    memory=cfg["memory"],group=cfg["group"])
    raw = (w/"bud.txt.xz").read_bytes()
    assert sha256(raw).hexdigest() == cfg["sha256"]
    cert = lzma.decompress(raw)
    fixed = json.loads((w/"bud-check.json").read_text())["bud"]
    assert sha256(cert).hexdigest() == fixed["rows_sha256"]
    code = (w/"verify.cpp").read_bytes()
    opening = b"                Segment x0,Segment x1,Segment y0,Segment y1) {\n        int parity="
    assert code.count(opening)==1
    mutant = code.replace(opening, opening.replace(b"        int parity=",
        b"        if (x.length+y.length == 0) return;\n        int parity="))
    with TemporaryDirectory() as tmp:
        d = Path(tmp)
        c.write(d/"chart",cfg["ratio_parts"])
        assert sha256((d/"chart").read_bytes()).hexdigest() == fixed["chart_sha256"]
        (d/"rows").write_bytes(cert)
        command = [str(d/"chart"),str(d/"rows"),str(cfg["shape_parts"]),str(cfg["depth"]),str(cfg.get("slots",1))]
        results = {}
        for name, text in [("original",code),("positive_digits_only",mutant)]:
            (d/"verify.cpp").write_bytes(text)
            subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3",
                            d/"verify.cpp","-o",d/"verify"],check=True)
            results[name]=json.loads(subprocess.check_output([d/"verify",*command],text=True))
            assert results[name]["failures"]==0
        assert results["original"]==fixed["closure"]
        assert all(results["positive_digits_only"][k]==results["original"][k]
                   for k in ("cells","intervals","atoms"))
    print(json.dumps(dict(source_sha256=sha256(code).hexdigest(),
                          table_sha256=sha256(cert).hexdigest(),**results),indent=2))

if __name__=="__main__":
    main()
