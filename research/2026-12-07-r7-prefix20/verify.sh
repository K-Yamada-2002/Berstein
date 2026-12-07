#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE AUDIT_BIN_LO AUDIT_BIN_HI
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
prior="$repo/research/2026-12-06-r7-outward/src"
atlas="$repo/research/2026-11-29-evening-palindrome/src"
p54="$repo/research/2026-12-07-r7-prefix21"
entry="$repo/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
case ${1-} in ''|--local-only) ;; *) exit 2;; esac
work=${AUDIT_WORKDIR:-}
if [[ -z "$work" ]]; then work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT; fi
mkdir -p "$work/previous"; cd -- "$work"
AUDIT_WORKDIR="$PWD/previous" bash "$p54/verify.sh" --local-only
W=13121212131113121212
B=1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,"$W"
LO=4373473940903/1000000000000
HI=109336921/25000000
truncate -s "$((60*60*281*32))" base-zeros.bin
python3 -B "$prior/directional-overlay.py" previous/previous/full candidate base-zeros.bin projected-zeros.bin split 3121213 13111312121213 31113121212131113121212 "$W"
python3 -B "$prior/audit-outward.py" previous/previous/full candidate
rm -- base-zeros.bin projected-zeros.bin
python3 -B "$here/src/project.py" previous/candidate candidate previous/adopted.bin projected.bin changed-sides.txt > projection-live.json
cmp projection-live.json "$here/receipts/projection.json"
cat "$here/bitmap/"removed.u32gap.xz.b64.part-* | base64 -d | xz -dc > removed.u32gap
python3 -B "$here/src/removed.py" apply projected.bin adopted.bin removed.u32gap
grep -Fv "  affected.bin" "$here/input-sha256.txt" | sha256sum -c -
node "$entry" candidate.dat candidate.json adopted.bin "$here/receipts/tight-entry.json" "$LO" "$HI" 11133/12132
python3 -B "$prior/outward-guard.py" "$LO" 24 11133/12132 "$B" > guard-python.json
node "$prior/outward-guard.mjs" "$LO" 24 11133/12132 "$B" > guard-independent.json
python3 -B "$prior/outward_seams.py" "$B" 24 > seams.json
node "$prior/independent_outward_seams.mjs" seams.json
echo "$(cat "$here/audit-source-sha256.txt")  $atlas/audit-closure.cpp" | sha256sum -c -
compiler=$(printenv CXX || echo g++)
workers=$(printenv AUDIT_JOBS || echo 2)
"$compiler" -std=c++17 -O3 -DNDEBUG "$atlas/audit-closure.cpp" -o stock-reclose
if [[ "$(printenv FULL_REPLAY || echo 0)" == 1 && ${1-} != --local-only ]]; then
 bash "$prior/fixed-stock.sh" . adopted.bin "$workers"
 exit 0
fi
python3 - "$atlas/audit-closure.cpp" "$here/src/check-transfer.inc" <<'PY2'
from pathlib import Path
import sys
p,q=map(Path,sys.argv[1:]);s=p.read_text()
assert s.count("int main(int argc,char** argv)")==1
Path('transfer.cpp').write_text(s.split("int main(int argc,char** argv)")[0]+q.read_text())
PY2
"$compiler" -std=c++17 -O3 -DNDEBUG -pthread transfer.cpp -o check-transfer
python3 - "$here/receipts/projection.json" "$here/receipts/parents.txt" <<'PY2'
import json,sys
j=json.load(open(sys.argv[1]))
assert open(sys.argv[2]).read().split()==list(map(str,j['parents']))
PY2
./check-transfer previous/candidate.dat previous/adopted.bin candidate.dat adopted.bin "$here/receipts/parents.txt" affected.bin "$workers" > transfer.json
sha256sum -c "$here/input-sha256.txt"
cmp transfer.json "$here/receipts/transfer.json"
[[ ${1-} == --local-only ]] && exit 0
./stock-reclose candidate.dat adopted.bin 0 17956 affected.bin > receipt.jsonl
python3 - <<'PY2'
import json
x=json.loads(open('receipt.jsonl').read().splitlines()[-1]);t=json.load(open('transfer.json'))
assert x['passed'] and x['geometry_range']==[0,17956] and x['failed_cells']==0
assert x['adopted_rows']==t['changed_parent_rows']==1611001
assert t['unchanged_parent_rows']+x['adopted_rows']==t['all_candidate_rows']==10648160
print(json.dumps(x))
PY2
