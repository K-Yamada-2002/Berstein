#!/usr/bin/env bash
set -euo pipefail
# Run replay-controls.sh first into this scratch directory.
repo=$(realpath "$1");out=$(realpath "$2");here=$(dirname "$(realpath "$0")")
p="$out/controls/bud"
status=0
printf '1593 2 33\n' | BERSTEIN_ACTIVE_STATE="$p/coarse.state" BERSTEIN_PRIORITY=1 BERSTEIN_MAX_POPS=1024 "$out/chunk" "$p/chart" "$p/rows" 16 5 120 "$p/capped.rows" >"$p/capped.log" || status=$?
test "$status" = 2
python3 -B "$here/source/migrate_refinement.py" "$p/coarse.state" "$p/chart" "$p/fine.chart" "$p/fine.state" >"$p/migration.json"
printf '1593 2 33\n' | BERSTEIN_RESTORE_STATE="$p/fine.state" BERSTEIN_PRIORITY=1 BERSTEIN_CONDITIONED=1 "$out/condition" "$p/fine.chart" "$p/rows" 32 5 120 "$p/fine.rows" >"$p/fine.log"
"$out/verify" "$p/fine.chart" "$p/fine.rows" 32 5 >"$p/fine-replay.json"
diff "$p/fine-replay.json" "$here/receipts/fine-replay.json"
# Exact same chart, only D doubles. Narrow old root atom and keep all
# non-root proof blocks; defer GC until the refined root is re-proved.
sed 's/else if(restore\&\&gc_every)collect_reachable(roots,restored_pops);/else if(restore\&\&gc_every\&\&!getenv("BERSTEIN_DEFER_INITIAL_GC"))collect_reachable(roots,restored_pops);/' "$out/generator/condition.cpp" >"$out/generator/height.cpp"
g++ -O3 -std=c++17 "$out/generator/height.cpp" -o "$out/height"
: >"$p/no-reopen.txt";status=0
printf '1593 15 16\n' | BERSTEIN_ACTIVE_STATE="$p/height-coarse.state" BERSTEIN_PRIORITY=1 BERSTEIN_MAX_POPS=1024 "$out/chunk" "$p/chart" "$p/rows" 16 5 120 "$p/height-capped.rows" >"$p/height-capped.log" || status=$?
test "$status" = 2
python3 -B "$here/source/migrate_height.py" "$p/height-coarse.state" "$p/chart" "$p/height.chart" "$p/rows" "$p/height.rows" "$p/height.state" 1593 15 30 "$p/no-reopen.txt" >"$p/height-migration.json"
printf '1593 30 31\n' | BERSTEIN_RESTORE_STATE="$p/height.state" BERSTEIN_DEFER_INITIAL_GC=1 BERSTEIN_PRIORITY=1 BERSTEIN_CHUNK=8 BERSTEIN_GC_EVERY=1024 "$out/height" "$p/height.chart" "$p/height.rows" 16 5 120 "$p/height-closed.rows" >"$p/height.log"
"$out/verify" "$p/height.chart" "$p/height-closed.rows" 16 5 >"$p/height-replay.json"
diff "$p/height-replay.json" "$here/receipts/height-replay.json"
