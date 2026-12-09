#!/bin/bash
set -euo pipefail
d=/tmp/ber-dec9-1500; p=$BER_WORK/berstein_work/numeric_20261207_2200
w=$1;n=$2;cd "$d/mid-$w"; test -s prepared-fixed.utc
date -u +%FT%TZ > scope.begin;set +e
PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 PREFERENCE_ORBITS=1 SCOPE_BATCH=32 SCOPE_THREADS=1 SCOPE_CHECKPOINT="$PWD/mid.zst" SCOPE_CHECKPOINT_ZSTD=1 SCOPE_CHECKPOINT_EVERY=20000 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 "$d/scope-wide" candidate.dat seed.bin entry-fixed.json.demand "$n" mid.bin regular > mid.jsonl 2> mid.err
e=$?;set -e
echo "$e" > mid.exit; date -u +%FT%TZ > scope.end; test "$e" = 0
lo=$(jq -r .guard_floor entry-fixed.json);hi=$(jq -r .upper entry-fixed.json)
root=$(jq -r '.root|join("/")' marked.json)
node "$p/main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json mid.bin entry-fixed.json "$lo" "$hi" "$root" > final-entry-audit.json
N=$(awk 'NR==1{print $2*$2}' candidate.dat)
"$d/stock" candidate.dat mid.bin 0 "$N" mid.bin > independent.out 2> independent.err
echo 0 > audit.exit
