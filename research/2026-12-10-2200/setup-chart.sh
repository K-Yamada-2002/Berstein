#!/bin/bash
set -euo pipefail
W=$(cd "$(dirname "$0")";pwd); cd "$W"
id=$1; B=$2; root=$3; L=$4; H=$5; width=$6; depth=$7
mkdir "$id"; cd "$id"; date -u +%FT%TZ > start
MARKED_ENTRY_SPEC="$root" python3 -B "$W/generate-directed.py" base "$B" --memory 2 --depth "$depth" --spine 10 --width "$width" --pitch 51/50 --shape-steps 15 --grid "${GRID:-32}" > graph.log
python3 -B "$W/atlas/bands-atomic.py" base atom >> graph.log
python3 -B "$W/atlas/add-balanced.py" atom test 3/2 >> graph.log
python3 -B "$W/audit-directed.py" test.dat test.json > atlas.json
python3 - test.dat <<'PY'
from pathlib import Path
import sys
n,e,L,H,t,P,_=map(int,Path(sys.argv[1]).open().readline().split()[1:])
Path('seed.bin').write_bytes(b'\1'*(n*n*(H-L+1)*t))
PY
ALL_ENTRY_CHARTS=choices.json MIN_DEMAND=1 PREFER_BALANCE=1 python3 -B "$W/entry-split.py" test.dat test.json "$root" "$L" "$H" "${ENTRY_DEPTH:-6}" seed.bin entry.json yes >entry.log
read -r lq hq < <(python3 -c 'import sys; from fractions import Fraction as F;print(*map(F,sys.argv[1:]))' "$L" "$H")
if ! node "$W/audit-split-physical.mjs" test.dat test.json seed.bin entry.json "$lq" "$hq" "$root" > entry-audit.json 2>entry-audit.err; then echo "no independently audited full entry" >&2; exit 4; fi
sha256sum test.dat test.json seed.bin entry.json entry.json.demand >source.sha256
date -u +%FT%TZ > ready
