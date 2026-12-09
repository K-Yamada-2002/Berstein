#!/bin/bash
set -euo pipefail
d=/tmp/ber-dec9-1500;u=$BER_WORK/berstein_work;p=$u/numeric_20261207_2200;q=$u/numeric_20261208_1500
B=$1; R=$2; L=$3; H=$4; dep=$5; key=$6
a=$p/main/research/2026-11-29-evening-palindrome/src
mkdir -p "$d/mid-$key";cd "$d/mid-$key"; date -u +%FT%TZ > begin.utc
python "$q/marked-exact-envelope.py" "$B" "$R" 120 > marked.json
node "$q/audit-marked-general.mjs" marked.json > guard.json
printf '%s\n%s\n' "$L" "$H" > endpoints
python - "$L" <<'PY'
from fractions import Fraction as F
import sys,json
j=json.load(open('guard.json'))
assert F(j['exact_range'][1])<F(sys.argv[1]),j['exact_range']
PY
MARKED_ENTRY_SPEC="$R" python "$q/generate-directed.py" base "$B" --memory 2 --depth "$dep" --spine 10 --width 120 --pitch 51/50 --shape-steps 12 --grid 32 > graph.log
python "$a/bands-atomic.py" base atom >> graph.log
python "$a/add-balanced.py" atom candidate 3/2 >> graph.log
python "$q/audit-directed.py" candidate.dat candidate.json > atlas.json
python - <<'PY'
from pathlib import Path
n,e,L,H,t,*_=map(int,Path('candidate.dat').open().readline().split()[1:])
Path('seed.bin').write_bytes(b'\1'*(n*n*(H-L+1)*t))
PY
PREFER_BALANCE=1 MIN_DEMAND=1 ALL_ENTRY_CHARTS=entries.json python "$p/entry-split.py" candidate.dat candidate.json "$R" "$L" "$H" 7 seed.bin entry.json yes > search.json
node "$p/main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json seed.bin entry.json "$L" "$H" "$R" > physical.json
sha256sum candidate.dat candidate.json seed.bin entry.json.demand > inputs.sha256
echo 0 > prepared
date -u +%FT%TZ > prepared.utc
