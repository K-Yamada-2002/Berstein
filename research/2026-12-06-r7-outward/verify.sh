#!/bin/bash
# Fixed certificate replay; no search and no dependence on Lean tape exports.
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
root=$(cd "$here/../.." && pwd)
atlas="$root/research/2026-11-29-evening-palindrome/src"
entry="$root/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
work=${AUDIT_WORKDIR:-}
if [[ -z "$work" ]];then work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT;fi
mkdir -p "$work"
cd -- "$work"
read -r WORD T U R STATES ADOPTED < "$here/profile.txt"
python3 -B "$atlas/generate-selective.py" base 1313,21312,311131213,312131113,3131,131212131 \
 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32
python3 -B "$atlas/bands-atomic.py" base atom
python3 -B "$atlas/add-balanced.py" atom full 3/2
python3 -B "$atlas/audit-input-unfolded.py" full.dat full.json
truncate -s "$((60*60*281*32))" zero-seed.bin
python3 -B "$here/src/directional-overlay.py" full candidate zero-seed.bin unused.bin split 3121213 "$WORD"
python3 -B "$here/src/audit-outward.py" full candidate
rm zero-seed.bin unused.bin
cat "$here"/bitmap/adopted.bits.xz.b64.part-* > adopted.b64
python3 -B "$atlas/pack.py" unpack adopted.b64 adopted.bin "$(cat "$here/mask-sha256.txt")"
sha256sum -c "$here/input-sha256.txt"
node "$entry" candidate.dat candidate.json adopted.bin "$here/entry.json" "$T" "$U" 11133/12132
B=1313,3131,21312,311131213,312131113,131212131,3121213,"$WORD"
python3 -B "$here/src/outward-guard.py" "$T" "$R" 11133/12132 "$B"
node "$here/src/outward-guard.mjs" "$T" "$R" 11133/12132 "$B"
python3 -B "$here/src/outward_seams.py" "$B" "$R" > seams.json
node "$here/src/independent_outward_seams.mjs" seams.json
python3 -B "$here/src/audit-asymmetry.py" "$here/asymmetric-witness.json"
python3 -B - "$T" "$U" "$STATES" "$ADOPTED" <<'PY'
import sys
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
t,u=map(F,sys.argv[1:3]);n,rows=map(int,sys.argv[3:5])
b=Path('adopted.bin').read_bytes()
assert len(b)==n*n*281*32 and b.count(1)==rows and set(b)=={0,1}
k=10**30;z=isqrt(53295*k*k)
assert t<F(14*z,739*k)<F(14*(z+1),739*k)<u
PY
[[ ${1-} == --local-only ]] && exit 0
cxx=${CXX:-g++}
"$cxx" -std=c++17 -O3 -DNDEBUG "$atlas/audit-closure.cpp" -o stock-reclose
jobs=${AUDIT_JOBS:-4}
[[ "$jobs" =~ ^[1-9][0-9]*$ && "$jobs" -le 32 ]]
bash "$here/src/fixed-stock.sh" . adopted.bin "$jobs"
