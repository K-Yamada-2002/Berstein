"""Display a fixed-scope execution receipt; no theorem is inferred by Python."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from datetime import datetime, timezone

p = argparse.ArgumentParser()
p.add_argument("log_dir", type=Path)
p.add_argument("data_dir", type=Path)
p.add_argument("--timing", type=Path)
p.add_argument("--require-full", action="store_true")
a = p.parse_args()
names = ["candidate.dat", "candidate.json", "adopted.bin", "atlas.dat"]
hashes = {f: sha256((a.data_dir / f).read_bytes()).hexdigest() for f in names}
checks = ['1a459cbde6d2024db89516701a149f84f1a98c68e85ccebe5c90f98e0b3b8562', 'bcd646174f5b1a7018329fa7d9593838b1caa3fabb42686744790a918b656fc0', 'fa8261bc0b8f3a305010db584f4acea02e12716bbc811fd9fb264985a837a63f', '027f12f85f974bfd31dec52bb5421d2b29099290fe170cd1a2408617dace9462']
if list(hashes.values()) != checks:
    raise SystemExit("input hash mismatch")
bitmap = (a.data_dir / "adopted.bin").read_bytes()
row_size = 281 * 32
if len(bitmap) != 3600 * row_size:
    raise SystemExit("invalid bitmap size")
out = []
for lo in range(0, 3600, 16):
    hi = min(3600, lo + 16)
    stem = a.log_dir / f"sweep-{lo}"
    marker = stem.with_suffix(".pass")
    if not marker.exists():
        continue
    leanlog = stem.with_suffix(".lean").read_text()
    raw = marker.read_text()
    m = re.fullmatch(r"accepted through (\d+): (\d+) cells, (\d+) adopted rows, elapsed_ms=(\d+); grouped=true\n?", raw)
    if not m or int(m[1]) != hi - 1 or not leanlog.endswith(raw):
        raise SystemExit(f"missing final Lean receipt for [{lo},{hi})")
    cells, rows = int(m[2]), int(m[3])
    subset = bitmap[lo*row_size:hi*row_size]
    actual_rows = subset.count(1)
    actual_cells = sum(1 in subset[i:i+32] for i in range(0, len(subset), 32))
    if (rows, cells) != (actual_rows, actual_cells):
        raise SystemExit(f"bitmap counts differ for [{lo},{hi})")
    export = json.loads(stem.with_suffix(".export").read_text().splitlines()[-1])
    if export["geometry_range"] != [lo, hi] or export["adopted_rows"] != rows or not export["passed"]:
        raise SystemExit(f"export accounting differs for [{lo},{hi})")
    out.append({"geometry_range": [lo, hi], "cells": cells, "rows": rows, "lean_ms": int(m[4])})
rows = sum(s["rows"] for s in out)
full = len(out) == 225 and rows == bitmap.count(1) == 23_754_172
if a.require_full and not full:
    raise SystemExit(f"partial replay only: {len(out)} / 225 shards, {rows} accepted rows")
data = {
    "source_main": "77c1b1c93f2b108e6c8313b3725375c72d24fec3",
    "interval": ["4.373676788060", "4.37373"],
    "lean_revision": "f054605aea4b840552cca2e725580bffd1e1b704",
    "mathlib_revision": "520045ab14e26149ee970e2e617ca04b09bde5d6",
    "artifact_sha256": hashes,
    "compiled_execution": {
        "full_successor_replay": full,
        "adopted_rows_accepted": rows,
        "cells_accepted": sum(s["cells"] for s in out),
        "geometries_checked": sum(s["geometry_range"][1]-s["geometry_range"][0] for s in out),
        "scope_total": 3600,
        "shards": out,
    },
    "full_table_kernel_reduction": False,
}
if a.timing:
    data["timing_text"] = a.timing.read_text().strip()
print(json.dumps(data, indent=2))
