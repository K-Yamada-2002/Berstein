#!/usr/bin/env bash
set -euo pipefail
here=$(dirname "$(realpath "$0")")
repo=$(realpath "$1");Y58=$(realpath "$2");Y70=$(realpath "$3");out=$(realpath -m "$4")
test ! -e "$out";mkdir -p "$out"
cd "$out"
xz -dc "$repo/research/2026-12-24-hazel-ratio-support/chart.xz" > chartP
xz -dc "$here/inputs/projected-P.rows.xz" > projected-P.rows
cp "$here/source/"* .
cp "$Y70/conditional31-v2.json" .
python3 -B transport_rows_any.py "$Y58" chartP projected-P.rows mapped > mapped-receipt.json
cp mapped/rows withnew.rows
python3 - <<'PY'
with open('withnew.rows')as f,open('oldonly.rows','w')as g:
 for i,line in enumerate(f):
  a,b=divmod(i//419//2,58)
  g.write(line if a<53 and b<53 else '\n')
PY
python3 -B remap_text_any.py --old-n 53 --new-n 58 < "$here/inputs/initial-missing.txt" > missing58.txt
python3 -B clone_rows.py
cmp mapping.txt "$here/receipts/mapping.txt"
g++ -O3 -std=c++17 local-check-original.cpp -o check
for N in 58 70;do
 if test "$N" = 58;then C="$Y58";else C="$Y70";fi
 export HAZEL_GEOMETRY_MASK="$C/geometry.mask" WAVE_SHAPE_MASK="$C/shape.mask"
 for n in oldonly withnew;do
  rows="$n.rows";test "$N" = 58 || rows="${n}70.rows"
  ./check "$C/chart" "$rows" 16 8 < "missing$N.txt" | awk '{print $1,$2,$3}' > "Y$N-$n.txt"
  cmp "Y$N-$n.txt" "$here/receipts/Y$N-$n.txt"
 done
done
python3 -B compare.py > summary.json
cmp summary.json "$here/receipts/summary.json"
echo 'All 2x2253 and 2x3542 independent fixed local arrays identical.'
