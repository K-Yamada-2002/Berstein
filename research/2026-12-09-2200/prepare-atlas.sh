#!/usr/bin/env bash
set -euo pipefail
# Args: pinned main checkout, matching diagnostics checkout, empty output,
# bans, left/right outward prefixes, lower, upper, atlas depth, width, entry depth
here=$(cd -- "$(dirname -- "$0")" && pwd)
main=$(cd "$1" && pwd); previous=$(cd "$2" && pwd); out=$3; shift 3
B=$1; mark=$2; lo=$3; hi=$4; depth=$5; width=$6; entrydepth=$7
A=$main/research/2026-11-29-evening-palindrome/src
Q=$main/research/2026-12-03-w13-closed/src
R=$previous/research/2026-12-08-1500
mkdir -p "$out"; cd "$out"
[[ -z "$(ls -A)" ]] || exit 2
date -u +%FT%TZ > start
MARKED_ENTRY_SPEC="$mark" python3 "$here/generate-directed.py" base "$B" --memory 2 --depth "$depth" --spine 10 --width "$width" --pitch 51/50 --shape-steps 15 --grid 32 > graph.log
python3 "$A/bands-atomic.py" base atom >>graph.log
python3 "$A/add-balanced.py" atom candidate 3/2 >>graph.log
python3 "$here/audit-directed.py" candidate.dat candidate.json > atlas.json
python3 "$here/marked-exact-envelope.py" "$B" "$mark" 100 > guard.json
node "$R/audit-marked-general.mjs" guard.json > guard-audit.json
python3 - "$lo" <<'PY'
from fractions import Fraction as F
from pathlib import Path
import json,sys
assert F(json.load(open('guard-audit.json'))['exact_range'][1])<F(sys.argv[1])
n,e,l,h,t,_,_=map(int,Path('candidate.dat').open().readline().split()[1:])
Path('seed.bin').write_bytes(b'\1'*(n*n*(h-l+1)*t))
PY
PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$here/entry-split.py" candidate.dat candidate.json "$mark" "$lo" "$hi" "$entrydepth" seed.bin entry.json yes > entry-propose.json
node "$Q/audit-split-physical.mjs" candidate.dat candidate.json seed.bin entry.json "$lo" "$hi" "$mark" > entry-audit.json
sha256sum candidate.dat candidate.json seed.bin entry.json.demand > inputs.sha256
