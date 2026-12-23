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
checks = ['24667bb9c4ed12f6d984a036af2ccf5f506972107147f059c1054b2f4fc63173', '182ea6b3075030e42d37b5b3a58ef9c944ee9ccb17406d7ceabe04be14f00018', '81de7df8775a0d3237d37f63812ea8b5f520592538ab059ac253371d65b919f6', '45db6222373381950f9e19014844e2228c8dd2454f6c52a571e96dd5e6aacdb0']
if list(hashes.values()) != checks:
    raise SystemExit("input hash mismatch")
bitmap = (a.data_dir / "adopted.bin").read_bytes()
row_size = 281 * 32
if len(bitmap) != 6724 * row_size:
    raise SystemExit("invalid bitmap size")
out = []
for marker in a.log_dir.glob("sweep-*.pass"):
    stem = marker.with_suffix("")
    claim = json.loads(stem.with_suffix(".export").read_text().splitlines()[-1])
    lo, hi = claim["geometry_range"]
    if not 0 <= lo < hi <= 6724 or stem.name not in (f"sweep-{lo}", f"sweep-{lo}-{hi}"):
        raise SystemExit(f"invalid geometry range for {marker}")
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
    out.append({"geometry_range": [lo, hi], "cells": cells, "rows": rows, "lean_ms": int(m[4]),
                "exporter": "original" if stem.name == f"sweep-{lo}" else "lazy-error-string"})
out.sort(key=lambda x: x["geometry_range"])
end = 0
for shard in out:
    lo, hi = shard["geometry_range"]
    if lo < end:
        raise SystemExit(f"overlapping accepted range [{lo},{hi})")
    end = hi
rows = sum(s["rows"] for s in out)
covered = sum(s["geometry_range"][1] - s["geometry_range"][0] for s in out)
full = covered == 6724 and rows == bitmap.count(1) == 4_167_714
if a.require_full and not full:
    raise SystemExit(f"partial replay only: {covered} of 6724 geometries; {rows} accepted rows")
data = {
    "source_main": "14bacf5f70efe248460ce7632bf3987119d94bb2",
    "interval": ["4.37347670335604129040107708…", "4.37347684"],
    "lean_revision": "f054605aea4b840552cca2e725580bffd1e1b704",
    "mathlib_revision": "520045ab14e26149ee970e2e617ca04b09bde5d6",
    "artifact_sha256": hashes,
    "compiled_execution": {
        "full_successor_replay": full,
        "adopted_rows_accepted": rows,
        "cells_accepted": sum(s["cells"] for s in out),
        "geometries_checked": sum(s["geometry_range"][1]-s["geometry_range"][0] for s in out),
        "scope_total": 6724,
        "shards": out,
    },
    "full_table_kernel_reduction": False,
}
if a.timing:
    data["timing_text"] = a.timing.read_text().strip()
print(json.dumps(data, indent=2))
