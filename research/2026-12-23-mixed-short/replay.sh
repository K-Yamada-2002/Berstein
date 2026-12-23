#!/usr/bin/env bash
set -euo pipefail
d=research/2026-12-23-mixed-short
p=$d/projective
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B -S "$d/universal_analytic.py" | diff -u "$d/universal_analytic.txt" -
python3 -B -S "$d/universal.py" | diff -u "$d/universal.json" -
python3 -B -S "$d/bridge_audit.py" | diff -u "$d/bridge_audit.json" -
python3 -B -S "$d/subset_audit.py" | diff -u "$d/subset_audit.json" -
python3 -B -S "$d/subset_cap.py" | diff -u "$d/subset_cap.json" -
python3 -B -S "$d/independent.py" | diff -u "$d/independent.json" -
python3 -B -S "$p/poly.py"
python3 -B -S "$p/graph.py" full "$tmp/full.graph"
cmp "$tmp/full.graph" "$d/receipts/projective-full-invariant.graph"
python3 -B -S "$p/graph_partial.py" petal "$tmp/petal.graph"
cmp "$tmp/petal.graph" "$d/receipts/projective-petal-partial-min.graph"
python3 -B -S "$p/graph_partial.py" full "$tmp/partial.graph"
cmp "$tmp/partial.graph" "$d/receipts/projective-full-partial-min.graph"
python3 -B -S "$p/old_table_box.py" "$tmp/petal.graph" | diff -u "$p/old_table_box.json" -
python3 -B -S research/2026-12-20-width/verify.py petal | diff -u research/2026-12-20-width/petal-check.json -
xz -dc "$d/receipts/full-affine-sample.mask.xz" > "$tmp/full.mask"
python3 -B -S "$p/certify.py" "$tmp/full.graph" "$tmp/full.mask" 12 > "$tmp/local.log"
test "$(grep -c '(True,' "$tmp/local.log")" -eq 12
xz -dc "$d/receipts/full-partial-poly2-fixed.mask.xz" > "$tmp/partial.mask"
python3 -B -S "$p/certify.py" "$tmp/partial.graph" "$tmp/partial.mask" 12 > "$tmp/partial.log"
test "$(grep -c '(True,' "$tmp/partial.log")" -eq 12
# These two local replays do not establish closure of either entire candidate.
printf '%s\n' 'all exact results and local controls replayed; not a new interval proof'
