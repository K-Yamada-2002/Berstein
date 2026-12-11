#!/bin/bash
set -uo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd); name=$1; budget=$2
cd "$D/charts/$name"
[[ -s start.demand ]] || exit 2
date -u +%FT%TZ >scope-start.utc
sha256sum candidate.dat candidate.json projected.bin start.demand >scope-inputs.sha256
TIMEFORMAT='real %R user %U sys %S'
{ time timeout 1800s env SCOPE_BATCH=40 SCOPE_THREADS=2 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 SCOPE_CHECKPOINT="$PWD/next.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=60000 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 "$D/scope" candidate.dat projected.bin start.demand "$budget" out.bin regular >scope.jsonl 2>scope.stderr; } 2>scope.time
e=$?; echo "$e" >scope.exit
date -u +%FT%TZ >scope-end.utc
exit 0
