#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
name=$1; root=$2; budget=$3;T=$4
cd "$D/fresh42/$name";p="roots/$root"
python3 - "$p" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1]); a,b=(json.loads((p/f'guard.{x}.json').read_text()) for x in ['py','js'])
assert a['passed'] and b['passed'] and a['root']==b['root'] and a['threshold']==b['threshold']
f=json.loads((p/'entry.audit.json').read_text());assert f['exact'] and f['root_rows']==1
PY
date -u +%FT%TZ >"$p/closure.start.utc"
TIMEFORMAT='real %R user %U sys %S'
set +e
{ time timeout 400s env SCOPE_THREADS="$T" SCOPE_BATCH=24 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 "$D/scope-bit-menu" candidate.dat seed.bin "$p/entry.json.demand" "$budget" "$p/out.bin" regular >"$p/closure.jsonl" 2>"$p/closure.err"; } 2>"$p/closure.time"
e=$?
echo "$e" >"$p/closure.exit"
date -u +%FT%TZ >"$p/closure.end.utc"
exit "$e"
