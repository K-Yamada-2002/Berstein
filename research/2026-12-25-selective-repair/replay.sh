#!/usr/bin/env bash
set -euo pipefail
HERE=$(realpath "$(dirname "$0")")
R=$(realpath "$1")/research
W=$(realpath -m "$2")
test ! -e "$W";mkdir -p "$W"
cd "$W"
python3 -B "$R/2026-12-24-hazel-ratio-support/make-control.py" "$R/2026-12-20-width"
g++ -O3 -std=c++17 "$R/2026-12-24-donor-rewire/source/repair.cpp" -o seed
g++ -O3 -std=c++17 "$R/2026-12-20-width/verify.cpp" -o verify
g++ -O3 -std=c++17 "$HERE/source/selective-focus.cpp" -o discover
unset WAVE_SHAPE_MASK HAZEL_RESTART HAZEL_CHECKPOINT HAZEL_PREFERRED HAZEL_REROUTE HAZEL_PARTIAL HAZEL_SATURATE HAZEL_TRIM HAZEL_DEEP_LIMIT HAZEL_RANGE_DELETIONS HAZEL_NO_FRONTIER_TIER HAZEL_POP_LIMIT HAZEL_FORCE_DELETE HAZEL_REPAIR_INVALIDATION HAZEL_DEMAND_TIER
export HAZEL_TIERED=1
for name in bud petal; do
 if [ "$name" = bud ];then root='1593 2 3'; forced='1669 30';else root='1036 2 33'; forced='979 30';fi
 export HAZEL_GEOMETRY_MASK="$PWD/$name.geometry"
 HAZEL_POP_LIMIT=1000 HAZEL_CHECKPOINT="$name.seed.bin" ./seed "$name.chart" "$name.rows" 16 5 180 "$name.seed.rows" <<<"$root" > "$name.seed.log" || test "$?" = 2
 for variant in baseline selective demand demand-selective;do
  unset HAZEL_REPAIR_INVALIDATION HAZEL_DEMAND_TIER
  if [[ "$variant" == *selective ]];then export HAZEL_REPAIR_INVALIDATION=30;fi
  if [[ "$variant" == demand* ]];then export HAZEL_DEMAND_TIER=1;fi
  out="$name.forced.$variant"
  env HAZEL_FORCE_DELETE="$forced" HAZEL_RESTART="$name.seed.bin" HAZEL_PREFERRED="$name.rows" HAZEL_PRIORITY=1 HAZEL_TRIM=1 ./discover "$name.chart" "$name.rows" 16 5 180 "$out.rows" "$name.seed.rows.deletions" <<<"$root" >"$out.log"
  ./verify "$name.chart" "$out.rows" 16 5 >"$out.verify.json"
 done
done
python3 -B "$HERE/summary.py" . | diff -u "$HERE/receipts/controls.json" -
