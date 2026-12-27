#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
src=$(CDPATH= cd -- "$here/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
python3 -BS "$here/active_run_bulk_cap.py" "$src"
cmp active-run-bulk-cap.json "$here/active-run-bulk-cap.json"
python3 -BS "$here/explicit_active_witness.py" "$src" > explicit-active-witness.json
cmp explicit-active-witness.json "$here/explicit-active-witness.json"
python3 -BS "$here/five_guard.py" "$src"
cmp five-guard.json "$here/five-guard.json"
python3 - "$src" <<'PY'
from pathlib import Path
import sys,json
from hashlib import sha256
w=Path(sys.argv[1])/'2026-12-20-width';sys.path.insert(0,str(w))
from chart import Chart
c=json.load(open(w/'hazel.json'));g=Chart(tuple(c['bans']),c['width'],c['grid'],c['scale'],memory=c.get('memory',2),split=tuple(c['split']),group=c['group'])
g.write(Path('chart'),c['ratio_parts'])
assert sha256(Path('chart').read_bytes()).hexdigest()=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
PY
python3 -BS "$here/audit_period.py" explicit-active-witness.json chart "$src/2026-12-25-revisable/branch/layers.json" "$src/2026-12-20-width/hazel.json" | diff -u "$here/period-audit.json" -
