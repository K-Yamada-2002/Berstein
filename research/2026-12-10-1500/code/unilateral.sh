#!/bin/bash
set -euo pipefail
W=$(cd "$(dirname "$0")";pwd);d=$W/$1; cd "$d"
test -s entry.json.demand;date -u +%FT%TZ > uni.begin
python3 -B "$W/unbalanced-menu.py" stock uni
python3 -B "$W/audit-menu.py" uni.dat uni.json >uni.atlas.json
set +e
PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 SCOPE_BATCH=48 SCOPE_THREADS=1 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 "$W/trace" uni.dat seed.bin entry.json.demand "${CAP:-70000}" uni.bin regular >uni.trace.log 2>uni.trace.err
ret=$?
set -e
echo "$ret" >uni.exit;date -u +%FT%TZ > uni.end
if [[ "$ret" == 1 ]]; then
 sed -n 's/^delete //p' uni.trace.log >uni.removals
 "$W/stock-removal" uni.dat seed.bin entry.json.demand uni.removals >uni.stock-removal.jsonl
fi
