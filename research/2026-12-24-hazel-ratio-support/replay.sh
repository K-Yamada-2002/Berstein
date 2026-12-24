#!/bin/bash
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
RESEARCH=$(realpath "$1") # absolute path to Berstein/research
WORK=$2
MODE=${3:-small}
WIDTH="$RESEARCH/2026-12-20-width"
mkdir -p "$WORK"; cd "$WORK"
cp "$HERE"/{make-tiered.py,make-mincapture.py,verify_product_hint.cpp,incremental-gc-hint.cpp} .
python3 -B "$HERE/make-control.py" "$WIDTH"
python3 -B make-tiered.py
g++ -O3 -std=c++17 tiered.cpp -o tiered
python3 -B make-mincapture.py
g++ -O3 -std=c++17 mincapture.cpp -o mincapture
g++ -O3 -std=c++17 "$WIDTH/verify.cpp" -o original
g++ -O3 -std=c++17 "$HERE/outer.cpp" -o outer
g++ -O3 -std=c++17 "$HERE/ratio-filter.cpp" -o ratio-filter
g++ -O3 -std=c++17 "$HERE/ratio-audit.cpp" -o ratio-audit
g++ -O3 -std=c++17 "$HERE/independent.cpp" -o independent
unset HAZEL_TIERED HAZEL_NO_FRONTIER_TIER HAZEL_CHECKPOINT HAZEL_RESTART HAZEL_PREFERRED WAVE_SHAPE_MASK
for name in bud petal; do
  export HAZEL_GEOMETRY_MASK="$PWD/$name.geometry"
  if [[ "$name" = bud ]]; then root='1593 2 3'; else root='1036 2 33'; fi
  printf '%s\n' "$root" | ./tiered "$name.chart" "$name.rows" 16 5 180 "$name-baseline.rows" > "$name-baseline.log"
  HAZEL_TIERED=1 ./tiered "$name.chart" "$name.rows" 16 5 180 "$name-tiered.rows" <<<"$root" > "$name-tiered.log"
  HAZEL_TIERED=1 ./mincapture "$name.chart" "$name.rows" 16 5 180 "$name-mincapture.rows" <<<"$root" > "$name-mincapture.log"
  for control in baseline tiered mincapture; do
    ./original "$name.chart" "$name-$control.rows" 16 5 > "$name-$control.verify.json"
    diff -u "$HERE/$name-$control.verify.json" "$name-$control.verify.json"
  done
done
./outer bud.chart bud.rows 16 - 3 0 bud-mid.del > bud-mid.json
diff -u "$HERE/bud-mid.json" bud-mid.json
python3 -B "$HERE/audit.py" bud.chart bud.shape 16 bud-mid.json --axes > bud-axis.txt
./ratio-filter bud-axis.txt bud.rows bud.witness > ratio-bud.json
./ratio-audit bud-axis.txt bud.rows bud.witness > ratio-bud.audit.json
diff -u "$HERE/ratio-bud.json" ratio-bud.json
diff -u "$HERE/ratio-bud.audit.json" ratio-bud.audit.json
[[ "$MODE" = full ]] || exit 0
xz -dc "$HERE/chart.xz" > chart
cp "$HERE"/{state-map.json,shape.mask,geometry.mask} .
python3 -B "$HERE/build-full.py" "$WIDTH" . full.rows
g++ -O3 -std=c++17 "$HERE/prune-hull.cpp" -o prune-hull
./prune-hull "$HERE/axes.bounds" full.rows > hull.rows 2> hull.json
diff -u "$HERE/hull.json" hull.json
./outer chart hull.rows 16 shape.mask 3 0 broad-d3.del > broad-d3.json
diff -u "$HERE/broad-d3.json" broad-d3.json
python3 -B "$HERE/audit.py" chart shape.mask 16 broad-d3.json --axes > broad-axis.txt
./independent broad-axis.txt broad-d3.del hull.rows 0 > broad-d3.audit.json
diff -u "$HERE/broad-d3.audit.json" broad-d3.audit.json
./ratio-filter broad-axis.txt hull.rows hull.witness > ratio-hull.json
./ratio-audit broad-axis.txt hull.rows hull.witness > ratio-hull.audit.json
diff -u "$HERE/ratio-hull.json" ratio-hull.json
diff -u "$HERE/ratio-hull.audit.json" ratio-hull.audit.json
sha256sum -c "$HERE/ratio-hull.witness.sha256"
python3 -B "$HERE/compare.py" broad-d3.del hull.witness > ratio-comparison.json
diff -u "$HERE/ratio-comparison.json" ratio-comparison.json
./ratio-filter broad-axis.txt full.rows full.witness > ratio-full.json
./ratio-audit broad-axis.txt full.rows full.witness > ratio-full.audit.json
diff -u "$HERE/ratio-full.json" ratio-full.json
diff -u "$HERE/ratio-full.audit.json" ratio-full.audit.json
sha256sum -c "$HERE/ratio-full.witness.sha256"
