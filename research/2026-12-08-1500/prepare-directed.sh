#!/bin/bash
# Build candidate coordinates, not a spectral proof.
set -euo pipefail
here=$(cd -- "$(dirname "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
work=$(realpath -m "$1")
lo=${2:-218666419513/50000000000}
hi=${3:-109336921/25000000}
width=${4:-75}
B=${5:-1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,13121212131113121212,1213111312}
[[ ! -e "$work" ]] || { echo "use a new work directory" >&2;exit 2;}
mkdir -p "$work"; cd "$work"
atlas="$repo/research/2026-11-29-evening-palindrome/src"
entry="$repo/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
guard="$repo/research/2026-12-06-r7-outward/src"
python3 "$here/generate-directed.py" base "$B" --memory 2 --depth 4 --spine 10 --width "$width" --pitch 51/50 --shape-steps 15 --grid 32 >graph.log
python3 "$atlas/bands-atomic.py" base atom >>graph.log
python3 "$atlas/add-balanced.py" atom candidate 3/2 >>graph.log
python3 "$here/audit-directed.py" candidate.dat candidate.json >atlas.json
python3 - <<'PY'
from pathlib import Path
n,e,L,H,t,_,_=map(int,Path('candidate.dat').open().readline().split()[1:])
with open('seed.bin','wb') as f:
 for _ in range(n*n): f.write(b'\1'*((H-L+1)*t))
PY
PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$here/entry-split.py" candidate.dat candidate.json 11133/12132 "$lo" "$hi" 4 seed.bin entry.json yes > search.json
node "$entry" candidate.dat candidate.json seed.bin entry.json "$lo" "$hi" 11133/12132 > entry-audit.json
python3 "$guard/outward-guard.py" "$lo" 28 11133/12132 "$B" > guard-python.json
node "$guard/outward-guard.mjs" "$lo" 28 11133/12132 "$B" > guard-independent.json
python3 "$guard/outward_seams.py" "$B" 28 > seams.json
node "$guard/independent_outward_seams.mjs" seams.json > seams-audit.json
sha256sum candidate.dat candidate.json seed.bin entry.json.demand > input-pins.txt
