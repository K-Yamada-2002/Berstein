#!/usr/bin/env bash
set -euo pipefail
HERE=$(realpath "$(dirname "$0")")
R=$(realpath "$1")/research
W=$(realpath -m "$2")
test ! -e "$W"
mkdir -p "$W"
cd "$W"
python3 -B "$R/2026-12-24-hazel-ratio-support/make-control.py" "$R/2026-12-20-width"
g++ -O3 -std=c++17 "$R/2026-12-24-donor-rewire/source/repair.cpp" -o seed
g++ -O3 -std=c++17 "$R/2026-12-20-width/verify.cpp" -o original
for name in partial-repair sparse-repair sparse-trim sparse-focus scale-checkpoint audit-scale test-run-mask; do
  g++ -O3 -std=c++17 "$HERE/source/$name.cpp" -o "$name"
done
./test-run-mask | diff -u "$HERE/receipts/run-mask-test.log" -
unset WAVE_SHAPE_MASK HAZEL_RESTART HAZEL_CHECKPOINT HAZEL_PREFERRED HAZEL_REROUTE HAZEL_PARTIAL HAZEL_SATURATE HAZEL_TRIM HAZEL_DEEP_LIMIT HAZEL_RANGE_DELETIONS HAZEL_NO_FRONTIER_TIER HAZEL_POP_LIMIT
export HAZEL_TIERED=1
check_root() {
 python3 - "$1" "$2" <<'PY'
import sys
r,a,b=map(int,sys.argv[2].split());x=list(map(int,open(sys.argv[1]).read().splitlines()[r].split()))
assert all(any(l<=i<h for l,h in zip(x[::2],x[1::2]))for i in range(a,b))
PY
}
for name in bud petal; do
 if [ "$name" = bud ]; then root='1593 2 3'; else root='1036 2 33'; fi
 export HAZEL_GEOMETRY_MASK="$PWD/$name.geometry"
 HAZEL_POP_LIMIT=1000 HAZEL_CHECKPOINT="$name.seed.bin" ./seed "$name.chart" "$name.rows" 16 5 180 "$name.seed.rows" <<<"$root" > "$name.seed.log" || test "$?" = 2
 for variant in partial-repair sparse-repair sparse-trim; do
   out="$name.$variant"
   opts=()
   if [ "$variant" = sparse-trim ]; then opts+=(HAZEL_TRIM=1); fi
   env HAZEL_RESTART="$name.seed.bin" HAZEL_PREFERRED="$name.rows" HAZEL_SATURATE=1 HAZEL_REROUTE=1 HAZEL_PARTIAL=1 HAZEL_PRIORITY=1 "${opts[@]}" ./"$variant" "$name.chart" "$name.rows" 16 5 180 "$out.rows" "$name.seed.rows.deletions" <<<"$root" > "$out.log"
   ./original "$name.chart" "$out.rows" 16 5 > "$out.verify.json"
   diff -u "$HERE/receipts/$out.verify.json" "$out.verify.json"
   check_root "$out.rows" "$root"
 done
 cmp "$name.partial-repair.rows" "$name.sparse-repair.rows"
done
mkdir -p fine-bud
python3 - <<'PY'
from pathlib import Path
f=16;p=Path('bud.chart').read_text().splitlines();h=list(map(int,p[0].split()));h[2]*=f;Path('fine-bud/chart').write_text(' '.join(map(str,h))+'\n'+'\n'.join(p[1:])+'\n')
with open('bud.rows')as a,open('fine-bud/rows','w')as b:
 for l in a:b.write(' '.join(str(f*int(x))for x in l.split())+'\n')
PY
./scale-checkpoint bud.seed.bin fine-bud/seed.bin 16
./audit-scale bud.seed.bin fine-bud/seed.bin 16
cp bud.geometry fine-bud/geometry
: > fine-bud/deletions
cd fine-bud
export HAZEL_GEOMETRY_MASK="$PWD/geometry"
env HAZEL_PREFERRED="$PWD/rows" HAZEL_TIERED=1 HAZEL_TRIM=1 HAZEL_PARTIAL=1 HAZEL_REROUTE=1 HAZEL_PRIORITY=1 HAZEL_RANGE_DELETIONS=1 HAZEL_RESTART="$PWD/seed.bin" ../sparse-focus chart rows 16 5 180 result.rows deletions <<<'1593 32 33' > result.log
../original chart result.rows 16 5 > result.verify.json
diff -u "$HERE/receipts/fine-bud.verify.json" result.verify.json
check_root result.rows '1593 32 33'
echo 'All seven fixed tables accepted with full requested roots, dense/sparse matched.'
