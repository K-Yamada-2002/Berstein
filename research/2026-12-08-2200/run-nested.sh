#!/bin/bash
set -euo pipefail
unset PYTHONOPTIMIZE AUDIT_BIN_LO AUDIT_BIN_HI
d=$(cd "$(dirname "$0")"&&pwd)
r="$d/receipts"; old="$d/../2026-12-08-1500"; main=$(realpath "$1");work=$2
[[ ! -e "$work" ]];mkdir -p "$work";cd "$work"
node "$d/src/audit-binary-local-outer.mjs" "$r/alternate-restricted-target.json" > alternate-restricted-audit.json
cmp alternate-restricted-audit.json "$r/alternate-restricted-audit.json"
cp "$r/third-entrance.jsonl" 22.results.jsonl
python3 "$old/marked-exact-envelope.py" '13,23,31,32' '121/212' 120 > 22.proposed.json
node "$old/audit-marked-general.mjs" 22.proposed.json > 22.audit.json
node "$d/src/audit-marked-binary-insert.mjs" 22.results.jsonl > third-audit.jsonl
cmp third-audit.jsonl "$r/third-entrance-audit.jsonl"
cat alternate-restricted-audit.json third-audit.jsonl
atlas="$main/research/2026-11-29-evening-palindrome/src"
stock="$atlas/audit-closure.cpp"
cp "$r/alternate-entry.json" inside-exact-hull.json
cp "$r/alternate.requests" alternate.request
read -r left right L H < <(python3 - <<'PY'
import json
x=json.load(open('inside-exact-hull.json'))['chain'][0]
print(x[2],x[3],x[0],x[1])
PY
)
MARKED_ENTRY_SPEC="$left/$right" python3 "$old/generate-directed.py" base 3 --memory 2 --depth 6 --spine 10 --width 125 --pitch 51/50 --shape-steps 15 --grid 32
python3 "$atlas/bands-atomic.py" base atom
python3 "$atlas/add-balanced.py" atom candidate 3/2
python3 "$old/audit-directed.py" candidate.dat candidate.json
python3 - <<'PY'
from pathlib import Path
import json
n,e,L,H,t,*_=map(int,Path('candidate.dat').open().readline().split()[1:])
a=bytearray(n*n*(H-L+1)*t)
Path('seed.bin').write_bytes(b'\1'*len(a))
for lo,hi,u,v,g,k,i,offset,j in json.load(open('inside-exact-hull.json'))['chain']:
 assert offset==(g*(H-L+1)+k-L)*t+i
 for q in range(j-i+1):a[offset+q]=1
Path('inside-exact-hull.json.demand').write_bytes(a)
PY
sha256sum -c "$r/alternate-inputs.sha256"
node "$main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json seed.bin inside-exact-hull.json "$L" "$H" "$left/$right"
echo "$(cat "$r/stock-source-sha256.txt")  $stock" | sha256sum -c -
python3 - "$stock" "$d/src/stock-removal-driver.inc" <<'PY' > replay.cpp
from pathlib import Path
import sys
p=Path(sys.argv[1]).read_text();sep='int main(int argc,char** argv)'
assert p.count(sep)==1
print('#include <sstream>\n'+p.split(sep,1)[0]+Path(sys.argv[2]).read_text())
PY
g++ -O3 -std=c++17 -DNDEBUG replay.cpp -o replay
./replay candidate.dat seed.bin inside-exact-hull.json.demand alternate.request > alternate.audit.jsonl
cmp "$r/alternate-stock-audit.jsonl" alternate.audit.jsonl
cat alternate.audit.jsonl
