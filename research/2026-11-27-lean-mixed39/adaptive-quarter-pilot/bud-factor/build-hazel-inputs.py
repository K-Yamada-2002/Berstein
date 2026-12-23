"""Regenerate the exact chart and mask from pinned main into a work directory."""
import json, lzma, sys
from pathlib import Path
from hashlib import sha256
sys.dont_write_bytecode=True
main=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()
d=main/"research/2026-12-20-width"
sys.path.insert(0,str(d))
from chart import Chart
cfg=json.loads((d/"hazel.json").read_text())
data=(d/"hazel.txt.xz").read_bytes()
assert sha256(data).hexdigest()==cfg["sha256"]
rows=lzma.decompress(data)
assert sha256(rows).hexdigest()==json.loads((d/"hazel-span.json").read_text())["rows_sha256"]
chart=Chart(tuple(cfg["bans"]),cfg["width"],cfg["grid"],cfg["scale"],
            split=tuple(cfg.get("split",())),memory=cfg.get("memory",2),group=cfg["group"])
chart.write(out/"hazel-chart",cfg["ratio_parts"])
(out/"hazel-rows").write_bytes(rows)
assert len(rows.splitlines())==1478232
(out/"nonempty-ids.txt").write_text("".join(f"{i}\n" for i,row in enumerate(rows.splitlines()) if row.strip()))
