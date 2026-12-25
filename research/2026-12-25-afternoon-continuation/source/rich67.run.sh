#!/bin/bash
set -euo pipefail
cd "$(dirname "$(realpath "$0")")"
export HAZEL_GEOMETRY_MASK="$PWD/../geometry.mask" WAVE_SHAPE_MASK="$PWD/../shape-16-6.mask"
export HAZEL_PREFERRED="$PWD/preferred.rows" HAZEL_CHECKPOINT="$PWD/rich67.bin"
export HAZEL_TIERED=1 HAZEL_PRIORITY=1 HAZEL_TRIM=1 HAZEL_DEMAND_TIER=1 HAZEL_REPAIR_INVALIDATION=12
export HAZEL_MIN_CAPTURE=100 HAZEL_CHECKPOINT_PERIOD=8192 HAZEL_CHECKPOINT_PRE=1
unset HAZEL_ORDER_RECOVER HAZEL_RESTART HAZEL_POP_LIMIT HAZEL_SATURATE HAZEL_REROUTE HAZEL_PARTIAL HAZEL_DEEP_LIMIT
date -Is > rich67.start
ulimit -v 2900000
set +e
{ time ../../repair/checkpoint-focus chart candidate.rows 16 8 490 rich67.rows <<< '1490282 67 68'; } > rich67.log 2>&1
rc=$?;date -Is >> rich67.start;echo "$rc">>rich67.log;exit "$rc"
