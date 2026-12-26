#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/short3211"
export HAZEL_GEOMETRY_MASK="$PWD/geometry"
export POOL_ROOT=60729 POOL_ROOT_LO=81 POOL_ROOT_HI=82
unset WAVE_SHAPE_MASK || true
# Wait only while actual already-started search processes are running, no idle padding.
for f in day26-pool{0..5}.log day26-alt{1..3}.log day26-halo2.log;do
 until grep -q '^FINAL rows ' "$f";do sleep 5;done
done
date -Is
EXPECTED_MISSING=1298352 python ../combine-day26.py neutral-resumed-checkpoint.bin day26-combined.bin day26-pool{0..5}.bin day26-alt{1..3}.bin day26-halo2.bin > day26-combine.log
python ../audit-pool.py day26-combined.bin day26-audited.bin chart geometry - ../pool-audit/check 6 > day26-audit.log
../pool-audit/import neutral-resumed-checkpoint.bin day26-audited.bin day26-start.deletions day26-grafted.bin 60729 81 82 4 > day26-graft.log
../core day26-grafted.bin > day26-grafted.core.json
# If the root is closed, leave it for independent complete replay; otherwise resume.
if python -c 'import json; assert json.load(open("day26-grafted.core.json"))["core_atoms"]==0';then
 HAZEL_TIERED=1 HAZEL_DEMAND_TIER=1 HAZEL_REPAIR_INVALIDATION=30 HAZEL_PRIORITY=1 HAZEL_TRIM=1 HAZEL_RESTART="$PWD/day26-grafted.bin" HAZEL_POP_LIMIT=16384 HAZEL_CHECKPOINT="$PWD/day26-resumed.bin" ../focus chart rows 16 8 600 day26-resumed.rows day26-start.deletions <<< '60729 81 82' > day26-resumed.log 2>&1 || test "$?" = 2
 ../core day26-resumed.bin > day26-resumed.core.json
 ../frontier day26-resumed.bin > day26-resumed.frontier.json
 cat day26-start.deletions day26-resumed.rows.deletions > day26-resumed-all.deletions
fi
date -Is
