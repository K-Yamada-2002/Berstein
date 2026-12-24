#!/bin/bash
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
RESEARCH=$(realpath "$1")
WORK=$2
mkdir -p "$WORK"; cd "$WORK"
mkdir -p ref/2026-12-23-hazel-short/shape-control
ln -sf "$RESEARCH/2026-12-20-width" ref/2026-12-20-width
cp "$HERE"/{config-shape.json,shape-K6-S16.mask} ref/2026-12-23-hazel-short/shape-control/
cp "$HERE"/{product-root-audit.py,geometry.mask,shape.mask,state-map.json} .
xz -dc "$HERE/chart.xz" > chart
BERSTEIN_RESEARCH="$PWD/ref" python3 -B product-root-audit.py 90 91 > root-audit.json
diff -u "$HERE/audit-90.json" root-audit.json

python3 -B "$HERE/shape-audit.py" chart shape.mask state-map.json > shape-audit.json
diff -u "$HERE/shape-audit.json" shape-audit.json

# The physical root 111111 has shape 8/13, strictly within state 1's cell 8.
python3 -B - <<'PY2'
from pathlib import Path
m=Path("shape.mask").read_text().split()
assert m[3][8] == '1'
m[3]=m[3][:8]+'0'+m[3][9:]
Path('shape-mutant.mask').write_text(f'{m[0]} {m[1]}\n'+'\n'.join(m[2:])+'\n')
PY2
if python3 -B "$HERE/shape-audit.py" chart shape-mutant.mask state-map.json > shape-mutant.log 2>&1; then
  echo "mutation unexpectedly passed" >&2; exit 1
fi
grep -q "'unsupported', 1" shape-mutant.log
