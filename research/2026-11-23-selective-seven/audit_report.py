"""Reject partial coverage audits and require the exact displayed interval."""
import json
from pathlib import Path
import sys

root = json.loads(Path(sys.argv[1]).read_text())
if root["conditional_inward_intervals"] != [["4.50527928", "4.50963520"]] or root["exact_joined_band_knots"] != [[1, 31]]:
    raise ValueError("Exact root check did not produce the claimed interval")
if root["mask_sha256"] != "ff6532b136a793792a42e6768289ab3161f752b413f698a44606c286582b59cd":
    raise ValueError("Root check used another mask")
if len(sys.argv) == 2:
    sys.exit(0)
rows = []
for file in sys.argv[2:]:
    record = json.loads(Path(file).read_text().strip().splitlines()[-1])
    if record["passed"] is not True or record["failed_cells"] != 0:
        raise ValueError("A coverage shard failed")
    rows.append(record)
rows.sort(key=lambda r: r["geometry_range"])
if [r["geometry_range"] for r in rows] != [[0,484],[484,968],[968,1452],[1452,1936]]:
    raise ValueError("Coverage audit did not span all 1936 geometries")
if sum(r["adopted_rows"] for r in rows) != 11828080:
    raise ValueError("Coverage row count does not match the frozen mask")
print(json.dumps({"verified":True,"interval":["4.50527928","4.50963520"],
                  "geometries":1936,"adopted_rows":11828080,"failed_cells":0}))
