#!/usr/bin/env bash
set -euo pipefail
HERE=$(realpath "$(dirname "$0")")
R=$(realpath "$1")/research
W=$(realpath -m "$2")
test ! -e "$W";mkdir -p "$W/receipts"
cp "$HERE"/receipts/*.receipt "$W/receipts/"
cd "$W"
xz -dc "$R/2026-12-24-fine-bridge/Y/chart.xz" | sed '1s/3328/208/' > old.chart
cp "$R/2026-12-24-fine-bridge/Y/geometry.mask" old.geometry.mask
cp "$R/2026-12-24-fine-bridge/Y/shape.mask" old.shape.mask
printf '[{"pair":["111111","1231"],"row":77489}]\n' > old.root-bindings.json
cp old.chart chart;cp old.geometry.mask geometry.mask;cp old.shape.mask shape.mask
cp old.root-bindings.json root-bindings.json
xz -dc "$HERE/projected-old.rows.xz" > projected-old.rows
cp "$HERE/source/local-check-original.cpp" .
cp "$R/2026-12-24-hazel-bridgeY/source/verify_product.cpp" .
g++ -O3 -std=c++17 local-check-original.cpp -o local-check
export HAZEL_GEOMETRY_MASK="$PWD/old.geometry.mask"
for a in '16 6' '32 8' '64 8';do python -B "$HERE/source/make-shape.py" . $a >/dev/null;done
for a in '16 6' '32 8' '64 8';do python -B "$HERE/source/audit-shape-refine.py" $a;done | diff -u "$HERE/receipts/old-shape-audit.jsonl" -
for v in old fresh fine32 fine64;do
 case "$v" in old) S=16;m=shape.mask;;fresh)S=16;m=shape-16-6.mask;;fine32)S=32;m=shape-32-8.mask;;fine64)S=64;m=shape-64-8.mask;;esac
 WAVE_SHAPE_MASK="$PWD/$m" ./local-check old.chart projected-old.rows "$S" 8 < "$HERE/receipts/targets.txt" | awk '{print $1,$2,$3}' | diff -u "$HERE/receipts/$v.receipt" -
done
python -B "$HERE/source/clone-partial.py" >/dev/null
python -B "$HERE/source/audit-graph.py" | diff -u "$HERE/receipts/graph-audit.json" -
cmp map.json "$HERE/receipts/map.json"
for a in '16 6' '32 8';do python -B "$HERE/source/make-shape.py" . $a >/dev/null;done
python -B "$HERE/source/audit-shape.py" 16 6 | diff -u "$HERE/receipts/shape-audit16.json" -
python -B "$HERE/source/audit-shape.py" 32 8 | diff -u "$HERE/receipts/shape-audit32.json" -
python -B "$HERE/source/remap-rows.py" projected-old.rows projected-clone.rows
python -B "$HERE/source/audit-remap.py" projected-old.rows projected-clone.rows | diff -u "$HERE/receipts/remap-audit.json" -
python -B "$HERE/source/targets.py" "$HERE/receipts/old.receipt"
export HAZEL_GEOMETRY_MASK="$PWD/geometry.mask"
for s in 16 32;do
 if [ "$s" = 16 ];then k=6;else k=8;fi
 WAVE_SHAPE_MASK="$PWD/shape-$s-$k.mask" ./local-check chart projected-clone.rows "$s" 8 < targets.txt | awk '{print $1,$2,$3}' | diff -u "$HERE/receipts/local-$s.receipt" -
done
python -B "$HERE/source/summary.py" . | diff -u "$HERE/receipts/summary.json" -
