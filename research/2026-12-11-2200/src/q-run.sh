#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
kind=$1; cap=$2; T=$3
cd "charts/q-$kind"
date -u +%FT%TZ >scope.start.utc
TIMEFORMAT='real %R user %U sys %S'
set +e
{ time timeout 1800s env SCOPE_BATCH=40 SCOPE_THREADS="$T" SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 SCOPE_CHECKPOINT="$PWD/q-next.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=120000 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 ../../scope candidate.dat projected.bin start.demand "$cap" out.bin regular >scope.jsonl 2>scope.stderr; } 2>scope.time
e=$?
echo "$e">scope.exit
date -u +%FT%TZ >scope.end.utc
exit "$e"
