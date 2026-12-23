#!/usr/bin/env bash
set -euo pipefail
d=research/2026-12-22-batched-closure
work=$(realpath -m "${1:?new working directory required}")
python3 -B "$d/build_inputs.py" "$work"
python3 -B "$d/build_narrow_dependency.py" "$work/narrow.hpp"
python3 -B - "$work/narrow.hpp" "$work/worklist_verify.hpp" <<'PY'
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text().replace('bool capture = false;','bool capture = false;\nvector<Row> certified;\nbool prefer_certified=false;')
s=s.replace('for (auto [l,h]:table[id]) {','for (auto [l,h]:(prefer_certified?certified[id]:table[id])) {')
Path(sys.argv[2]).write_text(s)
PY
cmp "$d/worklist_verify.hpp" "$work/worklist_verify.hpp"
sha256sum -c <<DIGESTS
4484f60cd7d2f8dc9247668c0a6ac3cf57d5eb5d10d6aec2d8170bb33d1c963b  $work/bud/chart
cfb543cb728aacae1c6bda499b8ee18ee99cd20d0711a572f31bee4376d909dc  $work/bud/rows
8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd  $work/hazel/chart
97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0  $work/hazel/rows
DIGESTS
cc=${CXX:-c++}
$cc -O3 -std=c++17 "$d/range_batch.cpp" -o "$work/range_batch"
$cc -O3 -std=c++17 "$d/closed_extract.cpp" -o "$work/closed_extract"
$cc -O3 -std=c++17 research/2026-12-20-width/verify.cpp -o "$work/original_verify"
printf '1593 2 3\n' | "$work/range_batch" "$work/bud/chart" "$work/bud/rows" 16 7 200000 180 1 "$work/bud-local.rows"
echo "a72ef73bdb5f144a1089237cc2cac27624dd0f78daf4b0c58163ba4f965b5cf3  $work/bud-local.rows" | sha256sum -c -
"$work/original_verify" "$work/bud/chart" "$work/bud-local.rows" 16 7 | diff -u "$d/bud-range-independent.log" -
printf '62405 90 91\n' | "$work/closed_extract" "$work/hazel/chart" "$work/hazel/rows" 16 8 2500000 875 0 "$work/hazel-local.rows" -
echo "49aa28dc8df22815432cc66300c272a8182504e62ec8fbf482a935400e3e24f2  $work/hazel-local.rows" | sha256sum -c -
"$work/original_verify" "$work/hazel/chart" "$work/hazel-local.rows" 16 8 | diff -u "$d/hazel-direct-independent.log" -
