#!/bin/bash
set -u
D=$(cd -- "$(dirname -- "$0")" && pwd)
cd "$D/charts/edge-context"
[[ "$(cat long-resume.exit)" == 3 ]]||exit 0
sha256sum -c scope-inputs.sha256 || exit 2
zstd -tq final-next.zst || exit 2
date -u +%FT%TZ >extended.start.utc
sha256sum final-next.zst >extended.base.sha256
TIMEFORMAT='real %R user %U sys %S'
{ time timeout 1800s env SCOPE_BATCH=40 SCOPE_THREADS=3 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 SCOPE_RESUME="$PWD/final-next.zst" SCOPE_RESUME_ZSTD=1 SCOPE_CHECKPOINT="$PWD/extended-next.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=100000 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 "$D/scope" candidate.dat projected.bin start.demand 820000 latest-out.bin regular >extended.jsonl 2>extended.stderr; } 2>extended.time
e=$?; echo "$e" >extended.exit
date -u +%FT%TZ >extended.end.utc
if [[ "$e" == 0 ]];then
 E=$D/replay/research/2026-12-03-w13-closed/src/audit-split-physical.mjs
 lo=4373472917116577/1000000000000000; hi=437347324127/100000000000
 node "$E" candidate.dat candidate.json latest-out.bin deep-entry.json "$lo" "$hi" 11133/12132 >final-entry.audit.json || exit 2
 ln -sf "$D/stock-reclose" stock-reclose
 { time bash "$D/replay/research/2026-12-06-r7-outward/src/fixed-stock.sh" . latest-out.bin 3 >final-stock.json; } 2>final-stock.time || exit 2
 sha256sum candidate.dat candidate.json latest-out.bin deep-entry.json >final-proof.sha256
fi
