#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
name=$1; budget=$2; old=$3; T=$4
cd "$D/charts/$name"
sha256sum -c "$D/checkpoint-info/$name.inputs.sha256"
zstd -tq "$old"
date -u +%FT%TZ >resume22.start.utc
TIMEFORMAT='real %R user %U sys %S'
set +e
{ time timeout 2100s env SCOPE_BATCH=40 SCOPE_THREADS="$T" SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 SCOPE_RESUME="$PWD/$old" SCOPE_RESUME_ZSTD=1 SCOPE_CHECKPOINT="$PWD/resume22-next.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=25000 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 "$D/scope-bit-menu" candidate.dat projected.bin start.demand "$budget" resume22-out.bin regular >resume22.jsonl 2>resume22.stderr; } 2>resume22.time
e=$?;echo "$e">resume22.exit
date -u +%FT%TZ >resume22.end.utc
exit "$e"
