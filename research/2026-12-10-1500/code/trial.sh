#!/bin/bash
set -euo pipefail
W=$(cd "$(dirname "$0")";pwd)
S="$W"
A="$W/atlas"
label=$1; B=$2; root=$3; L=$4; H=$5; width=$6; depth=${7:-4}
mkdir "$W/$label"; cd "$W/$label"; date -u +%FT%TZ >start.utc
MARKED_ENTRY_SPEC="$root" python3 -B "$S/generate-directed.py" base "$B" --memory "${MEMORY:-2}" --depth "$depth" --spine 10 --width "$width" --pitch 51/50 --shape-steps 15 --grid 32 >graph.log
python3 -B "$A/bands-atomic.py" base atom >>graph.log
python3 -B "$A/add-balanced.py" atom stock 3/2 >>graph.log
python3 -B "$W/mixed-menu.py" stock mixed >>graph.log
for mode in stock mixed; do python3 -B "$W/audit-menu.py" "$mode.dat" "$mode.json" >"$mode.atlas.json"; done
python3 -B "$S/marked-exact-envelope.py" "$B" "$root" 120 >guard.json
node "$S/audit-marked-general.mjs" guard.json >guard-audit.json
python3 - "$L" <<'PY'
from pathlib import Path
from fractions import Fraction
import sys,json
assert Fraction(json.load(open('guard-audit.json'))['exact_range'][1])<Fraction(sys.argv[1])
n,e,L,H,t,_,_=map(int,Path('stock.dat').open().readline().split()[1:])
Path('seed.bin').write_bytes(b'\1'*(n*n*(H-L+1)*t))
PY
PREFER_BALANCE=1 MIN_DEMAND=1 python3 -B "$W/entry-memory.py" stock.dat stock.json "$root" "$L" "$H" "${ENTRY_DEPTH:-7}" seed.bin entry.json yes >entry.log
for mode in stock mixed; do node "$W/audit-entry-memory.mjs" "$mode.dat" "$mode.json" seed.bin entry.json "$L" "$H" "$root" >"$mode.entry.json"; done
until [ -x "$W/scope" ] && [ -e "$W/compiled" ];do sleep 1;done
for mode in stock mixed;do
 (set +e; date -u +%FT%TZ > "$mode.begin"; PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 SCOPE_BATCH=48 SCOPE_THREADS=1 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 "$W/scope" "$mode.dat" seed.bin entry.json.demand "${CAP:-70000}" "$mode.bin" regular >"$mode.log" 2>"$mode.err"; echo $? >"$mode.exit"; date -u +%FT%TZ >"$mode.end") &
done
wait
