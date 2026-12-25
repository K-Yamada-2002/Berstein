#!/usr/bin/env bash
set -euo pipefail
H=$(realpath "$(dirname "$0")");R=$(realpath "$1")/research;W=$(realpath -m "$2")
test ! -e "$W";mkdir -p "$W";cd "$W"
xz -dc "$R/2026-12-24-fine-bridge/Y/chart.xz" | sed '1s/3328/208/' > old.chart
cp "$R/2026-12-24-fine-bridge/Y/geometry.mask" old.geometry.mask
cp "$R/2026-12-24-fine-bridge/Y/shape.mask" old.shape.mask
printf '[{"pair":["111111","1231"],"row":77489}]\n' > old.root-bindings.json
P="$R/2026-12-25-rooted-partial-clones/source"
python -B "$P/clone-partial.py" >/dev/null
python -B "$P/audit-graph.py" >/dev/null
python -B "$P/make-shape.py" . 16 6 >/dev/null
python -B "$P/audit-shape.py" 16 6 >/dev/null
cp "$R/2026-12-24-hazel-bridgeY/source/verify_product.cpp" .
cp "$H/source/check-imported.cpp" .
g++ -O3 -std=c++17 check-imported.cpp -o check
python - <<'PY'
from pathlib import Path
Path('empty.rows').write_bytes(b'\n'*(2*77*77*419))
PY
HAZEL_GEOMETRY_MASK="$PWD/geometry.mask" WAVE_SHAPE_MASK="$PWD/shape-16-6.mask" ./check chart empty.rows 16 8 "$H/imports.bin" 0 > receipt.txt 2> check.txt
diff -u "$H/receipts/compact-receipt.txt" receipt.txt
diff -u "$H/receipts/check.txt" check.txt
cp "$H/imports.bin" "$H/initial-projected-masks.tsv" .
python -B "$H/source/audit-gain.py" | diff -u "$H/receipts/gain.json" -
