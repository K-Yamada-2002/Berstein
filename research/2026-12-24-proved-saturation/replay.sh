#!/bin/bash
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
RESEARCH=$(realpath "$1")
WORK=$2
WIDTH="$RESEARCH/2026-12-20-width"
CONTROL="$RESEARCH/2026-12-24-hazel-ratio-support"
REWIRE="$RESEARCH/2026-12-24-donor-rewire"
mkdir -p "$WORK"; cd "$WORK"
python3 -B "$CONTROL/make-control.py" "$WIDTH"
g++ -O3 -std=c++17 "$REWIRE/source/repair.cpp" -o seed
g++ -O3 -std=c++17 -I"$REWIRE/source" "$HERE/source/saturate.cpp" -o saturate
g++ -O3 -std=c++17 "$WIDTH/verify.cpp" -o original
unset WAVE_SHAPE_MASK HAZEL_PREFERRED HAZEL_RESTART HAZEL_REROUTE HAZEL_PRIORITY HAZEL_POP_LIMIT HAZEL_CHECKPOINT HAZEL_NO_FRONTIER_TIER HAZEL_SATURATE
export HAZEL_TIERED=1
for name in bud petal; do
 if [ "$name" = bud ]; then root='1593 2 3'; else root='1036 2 33'; fi
 export HAZEL_GEOMETRY_MASK="$PWD/$name.geometry"
 HAZEL_POP_LIMIT=3000 HAZEL_CHECKPOINT="$name.seed.bin" ./seed "$name.chart" "$name.rows" 16 5 180 "$name.seed.rows" <<<"$root" > "$name.seed.log" || test "$?" = 2
 for mode in saturate sat-rewire; do
  out="$name-$mode"
  if [ "$mode" = sat-rewire ]; then
   HAZEL_RESTART="$name.seed.bin" HAZEL_SATURATE=1 HAZEL_REROUTE=1 ./saturate "$name.chart" "$name.rows" 16 5 180 "$out.rows" "$name.seed.rows.deletions" <<<"$root" > "$out.log"
  else
   HAZEL_RESTART="$name.seed.bin" HAZEL_SATURATE=1 ./saturate "$name.chart" "$name.rows" 16 5 180 "$out.rows" "$name.seed.rows.deletions" <<<"$root" > "$out.log"
  fi
  ./original "$name.chart" "$out.rows" 16 5 > "$out.verify.json"
  diff -u "$HERE/receipts/$out.verify.json" "$out.verify.json"
  python3 - "$out.rows" "$root" <<'PY'
from pathlib import Path
import sys
r,a,b=map(int,sys.argv[2].split());s=list(map(int,Path(sys.argv[1]).read_text().splitlines()[r].split()))
assert all(any(l<=x<h for l,h in zip(s[::2],s[1::2]))for x in range(a,b))
PY
 done
done
