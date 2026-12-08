#!/bin/bash
set -euo pipefail
unset PYTHONOPTIMIZE AUDIT_BIN_LO AUDIT_BIN_HI
here=$(cd "$(dirname "$0")" && pwd)
main=$(realpath "$1");work=$2;[[ ! -e "$work" ]];mkdir -p "$work";cd "$work"
old="$here/../2026-12-08-1500"
atlas="$main/research/2026-11-29-evening-palindrome/src"
stock="$atlas/audit-closure.cpp"; r="$here/receipts"
cp "$r/binary-depth6-entry.json" entry.json
read -r left right L H < <(python3 - <<'PY'
import json
x=json.load(open('entry.json'))['chain'][0]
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
for lo,hi,u,v,g,k,i,offset,j in json.load(open('entry.json'))['chain']:
 assert offset==(g*(H-L+1)+k-L)*t+i
 for q in range(j-i+1):a[offset+q]=1
Path('entry.json.demand').write_bytes(a)
PY
sha256sum -c "$r/inputs.sha256"
node "$main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json seed.bin entry.json "$L" "$H" "$left/$right"
echo "$(cat "$r/stock-source-sha256.txt")  $stock" | sha256sum -c -
python3 - "$stock" "$here/src/stock-removal-driver.inc" <<'PY' > replay.cpp
from pathlib import Path
import sys
p=Path(sys.argv[1]).read_text();sep='int main(int argc,char** argv)'
assert p.count(sep)==1
print('#include <sstream>\n'+p.split(sep,1)[0]+Path(sys.argv[2]).read_text())
PY
g++ -O3 -std=c++17 -DNDEBUG replay.cpp -o replay
./replay candidate.dat seed.bin entry.json.demand "$r/request.txt" >loss.jsonl
cmp "$r/independent-loss.jsonl" loss.jsonl
cat loss.jsonl
./replay candidate.dat seed.bin entry.json.demand "$r/binary-depth6-minimized.requests" > minimized.jsonl
cmp "$r/binary-depth6-minimized.audit.jsonl" minimized.jsonl
cat minimized.jsonl
