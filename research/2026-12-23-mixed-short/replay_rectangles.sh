#!/usr/bin/env bash
set -euo pipefail
d=research/2026-12-23-mixed-short
p=$d/projective
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
xz -dc "$d/receipts/full-partial-closed-candidate.mask.xz" > "$w/mask"
xz -dc "$d/receipts/full-partial-rect-exact.tsv.xz" > "$w/old.tsv"
c++ -O3 -std=c++17 "$p/fast_exact.cpp" -lgmpxx -lgmp -o "$w/check"
"$w/check" "$d/receipts/projective-full-partial-min.graph" "$w/mask" "$w/check.tsv"
cmp "$w/check.tsv" "$w/old.tsv"
python3 -B -S "$p/fast_records.py" "$d/receipts/projective-full-partial-min.graph" "$w/mask" "$w/check.tsv"
python3 -B -S "$p/rect_kernel.py" "$d/receipts/projective-full-partial-min.graph" "$w/mask" "$w/check.tsv" "$w/kernel"
# The kernel is empty; exact coverage of all remaining boxes is not established.
