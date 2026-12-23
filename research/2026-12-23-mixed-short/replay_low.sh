#!/usr/bin/env bash
set -euo pipefail
d=research/2026-12-23-mixed-short
p=$d/projective
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
for pair in 'projective-ab-invariant AB' 'projective-mix1317 mix1317'; do
    set -- $pair
    python3 -B -S "$p/language_audit.py" "$d/receipts/$1.graph" "$2" | diff -u "$p/language-$2.json" -
    python3 -B -S "$p/matrix_audit.py" "$d/receipts/$1.graph" | diff -u "$p/matrix-$2.json" -
done
xz -dc "$d/receipts/ab-affine-small.mask.xz" > "$w/ab.mask"
xz -dc "$d/receipts/mix1317-small.mask.xz" > "$w/mix.mask"
python3 -B -S "$p/root_boxes.py" "$d/receipts/projective-ab-invariant.graph" "$w/ab.mask" | diff -u "$d/receipts/ab-affine-roots.json" -
python3 -B -S "$p/root_boxes.py" "$d/receipts/projective-mix1317.graph" "$w/mix.mask" | diff -u "$d/receipts/mix1317-small-roots.json" -
python3 -B -S "$p/certify.py" "$d/receipts/projective-ab-invariant.graph" "$w/ab.mask" 0 14:42:0:3:4:19 | grep '(True,'
python3 -B -S "$p/certify.py" "$d/receipts/projective-mix1317.graph" "$w/mix.mask" 0 28:28:0:3:4:19 | grep '(True,'
python3 -B -S "$p/deeper_root.py" "$d/receipts/projective-ab-invariant.graph" "$w/ab.mask" 0:42:1:2:4:12 3 4
