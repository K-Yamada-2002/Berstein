#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
old=$(cd -- "$here/../.." && pwd)
mode=${1:-}
case "$mode" in "") source=audit-direct.cpp;; --plain) source=audit.cpp;; --sweep) source=audit-sweep.cpp;; *) exit 2;; esac
python3 -B "$old/scripts/check_upstream.py"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
python3 -B "$here/generate.py" eleven 313,12131213121 --memory 2 --depth 4 --spine 8 --width 140 --pitch 51/50 --shape-steps 10
python3 -B "$here/bands-atomic.py" eleven atomic
python3 -B "$here/add-balanced.py" atomic candidate 3/2
python3 -B "$here/pack.py" unpack "$here/adopted.bits.xz.b64" adopted.bin a0e5ff07122e273c5a6b838f144e1d56556c581234e0296a3ecd277a959bb976
printf '%s  %s\n' 8beb661b678ad2d1a08be9a541a5127cf03b9541bd30665414c67d7ba04f2b80 candidate.dat | sha256sum -c -
python3 -B "$here/audit-complete-semantics.py" candidate.dat candidate.json "$here/chain.json"
node "$here/audit-roots.mjs" candidate.dat candidate.json adopted.bin "$here/chain.json"
for left in 13331 13322 13321 133211; do
 node "$here/guard-audit.mjs" 313,12131213121 "$left" 12211 16 4471970000000000
done
"${CXX:-c++}" -O3 -std=c++17 "$here/$source" -o audit
pids=()
for a in 0 193 386 579 772 965;do
 b=$((a+193));if ((b>1156));then b=1156;fi
 ./audit candidate.dat adopted.bin "$a" "$b" >"slice-$a.log" 2>&1 &
 pids+=("$!")
done
failed=0
for p in "${pids[@]}";do wait "$p"||failed=1;done
for a in 0 193 386 579 772 965;do tail -n1 "slice-$a.log";done
test "$failed" = 0
python3 -B - <<'PY'
import json
from pathlib import Path
data=[json.loads(p.read_text().splitlines()[-1]) for p in Path('.').glob('slice-*.log')]
ranges=sorted(c['geometry_range'] for c in data)
assert ranges[0][0]==0 and ranges[-1][1]==1156 and all(a[1]==b[0] for a,b in zip(ranges,ranges[1:]))
assert all(c['passed'] and not c['failed_cells'] for c in data)
assert sum(c['adopted_rows'] for c in data)==7890579
print(json.dumps(dict(verified=True,geometries=1156,rows=7890579,interval=["4.47197","4.47214"])))
PY
