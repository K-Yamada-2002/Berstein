#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE AUDIT_BIN_LO AUDIT_BIN_HI
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
atlas="$repo/research/2026-11-29-evening-palindrome/src"
prior="$repo/research/2026-12-06-r7-outward/src"
entry="$repo/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
case ${1-} in ''|--local-only) ;; *) exit 2;; esac
work=${AUDIT_WORKDIR:-}
if [[ -z "$work" ]]; then work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT; fi
mkdir -p "$work"; cd -- "$work"
W=13121212131113121212121
B=1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,"$W"
LO=43734765611/10000000000
HI=109336921/25000000
python3 -B "$atlas/generate-selective.py" base 1313,21312,311131213,312131113,3131,131212131 \
  --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32
python3 -B "$atlas/bands-atomic.py" base atom
python3 -B "$atlas/add-balanced.py" atom full 3/2
python3 -B "$atlas/audit-input-unfolded.py" full.dat full.json
truncate -s "$((60*60*281*32))" zero-seed.bin
python3 -B "$prior/directional-overlay.py" full candidate zero-seed.bin unused.bin split 3121213 13111312121213 31113121212131113121212 "$W"
python3 -B "$prior/audit-outward.py" full candidate
rm -- zero-seed.bin unused.bin
cat "$here"/bitmap/adopted.bits.xz.b64.part-* | base64 -d | xz -dc > adopted.bin
sha256sum -c "$here/input-sha256.txt"
node "$entry" candidate.dat candidate.json adopted.bin "$here/entry.json" "$LO" "$HI" 11133/12132
python3 -B "$prior/outward-guard.py" "$LO" 24 11133/12132 "$B" > guard-python.json
node "$prior/outward-guard.mjs" "$LO" 24 11133/12132 "$B" > guard-independent.json
python3 -B "$prior/outward_seams.py" "$B" 24 > seams.json
node "$prior/independent_outward_seams.mjs" seams.json
python3 -B - <<'PY'
from pathlib import Path
from fractions import Fraction as Q
import json
b=Path('adopted.bin').read_bytes()
assert len(b)==140*140*281*32 and set(b)=={0,1} and b.count(1)==12_251_402
a=json.load(open('guard-python.json')); d=json.load(open('guard-independent.json'))
assert len(a['near'])==len(d['near'])==48 and d['passed']
assert all(z['passed'] and not z.get('unresolved_count',0) for z in [a['bulk'],*a['near']])
x=Q('43734765611/10000000000')
assert x==Q(a['threshold'])==Q(d['threshold']) and x<Q('4.3734766173549999126075')<Q('109336921/25000000')
PY
[[ ${1-} == --local-only ]] && exit 0
echo "$(cat "$here/audit-source-sha256.txt")  $atlas/audit-closure.cpp" | sha256sum -c -
"${CXX:-g++}" -std=c++17 -O3 -DNDEBUG "$atlas/audit-closure.cpp" -o stock-reclose
bash "$prior/fixed-stock.sh" . adopted.bin "${AUDIT_JOBS:-2}"
