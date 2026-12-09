#!/bin/bash
set -euo pipefail
w=$1; d=/tmp/ber-dec9-1500; q=$d/base18; u=$BER_WORK/berstein_work
p=$u/numeric_20261207_2200; t=$u/numeric_20261208_1500
s=$p/main/research/2026-12-06-r7-outward/src; f=$p/main/research/2026-12-07-r7-prefix20/src
a=$p/main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs
mkdir -p "$d/$w";cd "$d/$w"; date -u +%FT%TZ > start.utc
trunc="$q/empty-source.bin"
A=(3121213 13111312121213 31113121212131113121212 131212121311131212 "$w")
B="1313,3131,21312,311131213,312131113,131212131,$(IFS=,;echo "${A[*]}")"
python "$t/marked-exact-envelope.py" "$B" 11133/12132 120 > marked.json
node "$t/audit-marked-general.mjs" marked.json > guard.json
L=$(python - <<'PY'
from fractions import Fraction as F
from pathlib import Path
import json
g=F(json.loads(Path('guard.json').read_text())['exact_range'][1])
S=10**22;h=F('4.373473241262008878706334211');assert g<h
t=max(g+(h-g)/16,h-F(1,10**8))
print(F(-(-S*t.numerator//t.denominator),S))
PY
)
H=437347324127/100000000000; printf '%s\n%s\n' "$L" "$H" > endpoints
python "$s/directional-overlay.py" "$q/full" candidate "$trunc" scratch split "${A[@]}" > overlay.json
rm scratch
python "$s/audit-outward.py" "$q/full" candidate > atlas.json
python "$f/project.py" "$q/candidate" candidate "$q/adopted.bin" projected.bin side-map > projection.json
PREFER_BALANCE=1 MIN_DEMAND=1 MAX_ATOMS=13 ALL_ENTRY_CHARTS=entries.json python "$p/entry-split.py" candidate.dat candidate.json 11133/12132 "$L" "$H" 4 projected.bin entry.json no > search.json
node "$a" candidate.dat candidate.json projected.bin entry.json "$L" "$H" 11133/12132 > physical.json
python - <<'PY'
from pathlib import Path
from fractions import Fraction as F
import numpy as np,json
P=Path('projected.bin');L,H=map(F,Path('endpoints').read_text().splitlines())
r=json.load(open('entry.json')); assert F(r['guard_floor'])==L and F(r['upper'])==H
with open('demand.bin','wb')as o:o.truncate(P.stat().st_size)
d=np.memmap('demand.bin',dtype='u1',mode='r+',shape=(P.stat().st_size,))
for a in r['chain']:
 i,p,j=a[6:9];d[p:p+j-i+1]=1
d.flush()
PY
sha256sum candidate.dat candidate.json projected.bin demand.bin > inputs.sha256
date -u +%FT%TZ > prepared.utc
