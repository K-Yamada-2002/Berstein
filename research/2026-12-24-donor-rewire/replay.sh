#!/bin/bash
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
RESEARCH=$(realpath "$1")
WORK=$2
WIDTH="$RESEARCH/2026-12-20-width"
CONTROL="$RESEARCH/2026-12-24-hazel-ratio-support"
mkdir -p "$WORK"
cd "$WORK"
python3 -B "$CONTROL/make-control.py" "$WIDTH"
g++ -O3 -std=c++17 "$HERE/source/repair.cpp" -o repair
g++ -O3 -std=c++17 "$WIDTH/verify.cpp" -o original
unset WAVE_SHAPE_MASK HAZEL_PREFERRED HAZEL_RESTART HAZEL_REROUTE HAZEL_PRIORITY HAZEL_POP_LIMIT HAZEL_CHECKPOINT HAZEL_NO_FRONTIER_TIER
export HAZEL_TIERED=1
for name in bud petal; do
 if [ "$name" = bud ]; then root='1593 2 3'; else root='1036 2 33'; fi
 export HAZEL_GEOMETRY_MASK="$PWD/$name.geometry"
 for lim in 200 1000 3000; do
  out="$name-pop$lim"
  HAZEL_POP_LIMIT=$lim HAZEL_CHECKPOINT="$out.seed.bin" ./repair "$name.chart" "$name.rows" 16 5 180 "$out.seed.rows" <<<"$root" > "$out.seed.log" || test "$?" = 2
  for mode in no-reroute reroute; do
   if [ "$mode" = reroute ]; then
    receipt="$out.verify.json"
    HAZEL_RESTART="$out.seed.bin" HAZEL_REROUTE=1 ./repair "$name.chart" "$name.rows" 16 5 180 "$out.rows" "$out.seed.rows.deletions" <<<"$root" > "$out.log"
    rows="$out.rows"
   else
    receipt="$out.no-reroute.verify.json"
    HAZEL_RESTART="$out.seed.bin" ./repair "$name.chart" "$name.rows" 16 5 180 "$out.no-reroute.rows" "$out.seed.rows.deletions" <<<"$root" > "$out.no-reroute.log"
    rows="$out.no-reroute.rows"
   fi
   ./original "$name.chart" "$rows" 16 5 > "$receipt"
   diff -u "$HERE/receipts/$receipt" "$receipt"
   python3 - "$rows" "$root" <<'PY'
from pathlib import Path
import sys
r,a,b=map(int,sys.argv[2].split()); s=list(map(int,Path(sys.argv[1]).read_text().splitlines()[r].split()))
assert all(any(l<=x<h for l,h in zip(s[::2],s[1::2])) for x in range(a,b))
PY
  done
 done
done
