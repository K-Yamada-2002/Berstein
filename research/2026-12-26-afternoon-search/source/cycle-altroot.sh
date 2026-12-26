#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/shortboth"
export HAZEL_GEOMETRY_MASK="$PWD/geometry" WAVE_SHAPE_MASK="$PWD/shape-alt.mask"
export POOL_ROOT=119833 POOL_ROOT_LO=51 POOL_ROOT_HI=52
until grep -q '^FINAL rows ' day26-altroot-pool.log;do sleep 5;done
date -Is
EXPECTED_MISSING=2956341 python ../combine-day26.py alt-checkpoint.bin day26-altroot-combined.bin day26-altroot-pool.bin > day26-altroot-combine.log
python ../audit-pool.py day26-altroot-combined.bin day26-altroot-audited.bin chart geometry shape-alt.mask ../pool-audit/check 3 > day26-altroot-audit.log
../pool-audit/import alt-checkpoint.bin day26-altroot-audited.bin alt-result.rows.deletions day26-altroot-grafted.bin 119833 51 52 3 > day26-altroot-graft.log
../core day26-altroot-grafted.bin > day26-altroot-grafted.core.json
if python -c 'import json; assert json.load(open("day26-altroot-grafted.core.json"))["core_atoms"]==0';then
 HAZEL_TIERED=1 HAZEL_DEMAND_TIER=1 HAZEL_REPAIR_INVALIDATION=30 HAZEL_PRIORITY=1 HAZEL_TRIM=1 HAZEL_PREFERRED="$PWD/preferred.rows" HAZEL_RESTART="$PWD/day26-altroot-grafted.bin" HAZEL_POP_LIMIT=16384 HAZEL_CHECKPOINT="$PWD/day26-altroot-resumed.bin" ../focus chart rows 16 8 600 day26-altroot-resumed.rows alt-result.rows.deletions <<< '119833 51 52' > day26-altroot-resumed.log 2>&1 || test "$?" = 2
 ../core day26-altroot-resumed.bin > day26-altroot-resumed.core.json
 ../frontier day26-altroot-resumed.bin > day26-altroot-resumed.frontier.json
 cat alt-result.rows.deletions day26-altroot-resumed.rows.deletions > day26-altroot-resumed-all.deletions
fi
date -Is
