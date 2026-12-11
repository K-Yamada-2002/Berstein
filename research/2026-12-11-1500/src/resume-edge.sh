#!/bin/bash
set -u
D=$(cd -- "$(dirname -- "$0")" && pwd)
cd "$D/charts/edge-context"
for ((x=0;x<300;x++));do [[ -s scope.exit ]]&&break;sleep 1;done
[[ -s scope.exit ]]||exit 2
e=$(cat scope.exit)
[[ "$e" == 3 || "$e" == 137 ]]||exit 0
[[ -s next.zst ]]||exit 2
sha256sum -c scope-inputs.sha256 || exit 2
zstd -tq next.zst || exit 2
date -u +%FT%TZ >resume.start.utc
sha256sum next.zst >resume.base.sha256
TIMEFORMAT='real %R user %U sys %S'
{ time timeout 1800s env SCOPE_BATCH=40 SCOPE_THREADS=3 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 SCOPE_RESUME="$PWD/next.zst" SCOPE_RESUME_ZSTD=1 SCOPE_CHECKPOINT="$PWD/deep-next.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=100000 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 "$D/scope" candidate.dat projected.bin start.demand 420000 deep-out.bin regular >resume.jsonl 2>resume.stderr; } 2>resume.time
e=$?; echo "$e" >resume.exit
date -u +%FT%TZ >resume.end.utc
