#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
while read -r id bans root lo hi wid depth; do
(
 cd "$id"
 read -r lq hq < <(python3 -c 'import sys; from fractions import Fraction as F;print(*map(F,sys.argv[1:]))' "$lo" "$hi")
 node ../audit-split-physical.mjs test.dat test.json seed.bin entry.json "$lq" "$hq" "$root" > entry-audit.json
 sha256sum test.dat test.json seed.bin entry.json entry.json.demand > source.sha256
 date -u +%FT%TZ > ready
 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 SCOPE_BATCH=48 SCOPE_THREADS=1 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 ../scope test.dat seed.bin entry.json.demand "${BUDGET:-700000}" final.bin regular >scope.log 2> scope.err
) &
done < chart-params.tsv
wait
