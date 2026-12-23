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
checks = [
    "1167c35b12823060c4d7a7e9612911ec5a8f25ed372f113c13226bc3d5a9c709",
    "c49a1f943dbf81c95605b42bd88b6512d485c4d779b47324e3df2c17058f3160",
    "6c36231f7f01e474cd3e3d5e3af2b0416ce18b7b97365d8c1fbcd76a3e1edcf9",
    "a7af07d4b7d71a91f3aa1741c4ea0245fec0476a595754dc0e0dfbba730907bc",
]
if list(hashes.values()) != checks:
    raise SystemExit("input hash mismatch")
bitmap = (a.data_dir / "adopted.bin").read_bytes()
row_size = 281 * 32
if len(bitmap) != 6400 * row_size:
    raise SystemExit("invalid bitmap size")
out = []
for lo in range(0, 6400, 64):
    hi = lo + 64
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
full = len(out) == 100 and rows == bitmap.count(1) == 6_787_597
if a.require_full and not full:
    raise SystemExit(f"partial replay only: {len(out)} / 100 shards, {rows} accepted rows")
data = {
    "source_main": "7b76e815972c9a1eca45f0bbe38c8147dcb451f1",
    "interval": ["4.373637185009", "4.373676789"],
    "lean_revision": "f054605aea4b840552cca2e725580bffd1e1b704",
    "mathlib_revision": "520045ab14e26149ee970e2e617ca04b09bde5d6",
    "artifact_sha256": hashes,
    "compiled_execution": {
        "full_successor_replay": full,
        "adopted_rows_accepted": rows,
        "cells_accepted": sum(s["cells"] for s in out),
        "geometries_checked": 64 * len(out),
        "scope_total": 6400,
        "shards": out,
    },
    "full_table_kernel_reduction": False,
}
if a.timing:
    data["timing_text"] = a.timing.read_text().strip()
print(json.dumps(data, indent=2))
