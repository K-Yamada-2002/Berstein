#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
run(){
  local name="$1" root="$2" seed="$3" del="$4" expected="$5"
  (
    cd "$name"
    export HAZEL_GEOMETRY_MASK="$PWD/geometry" POOL_ROOT="$root" POOL_ROOT_LO=81 POOL_ROOT_HI=82
    unset WAVE_SHAPE_MASK || true
    for i in 0 1 2;do POOL_SHARD="$i" POOL_SHARDS=3 ../neutral-pool-shard chart rows "$del" "$seed" "final-pool$i.bin" 8192 480 > "final-pool$i.log" 2>&1 & done
    wait
    for i in 0 1 2;do grep '^FINAL' "final-pool$i.log";done
    EXPECTED_MISSING="$expected" python ../combine-day26.py "$seed" final-combined.bin final-pool{0..2}.bin > final-combine.log
    python ../audit-pool.py final-combined.bin final-audited.bin chart geometry - ../pool-audit/check 3 > final-audit.log
    ../pool-audit/import "$seed" final-audited.bin "$del" final-grafted.bin "$root" 81 82 2 > final-graft.log
    ../core final-grafted.bin > final-grafted.core.json
    cat final-audit.log final-graft.log final-grafted.core.json
  )
}
run mixedBA 60729 day26-checkpoint.bin day26.rows.deletions 1722519 > final-mixedBA.log 2>&1 &
run short21123 26371 day26-raw-checkpoint.bin day26-raw.rows.deletions 1520801 > final-short21123.log 2>&1 &
wait
date -Is
cat final-mixedBA.log final-short21123.log
