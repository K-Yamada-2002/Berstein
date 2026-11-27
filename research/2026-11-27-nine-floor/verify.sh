#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
previous=$(cd -- "$here/../2026-11-26-atomic-floor" && pwd)
python3 -B "$repo/scripts/check_upstream.py"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
python3 -B "$previous/generate.py" base 313,312131213 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10
python3 -B "$previous/bands-atomic.py" base atomic
python3 -B "$previous/add-balanced.py" atomic candidate 3/2
printf '%s  %s\n' 944dea7b67cc989cf7884a56826ede15f3339ae0167bad50cd5579c0b3344bcb candidate.dat | sha256sum -c -
python3 -B "$previous/pack.py" unpack "$here/adopted.bits.xz.b64" frozen.bin c937277b8bb7b18ab4f26ef05d9c06b609939799de9ae4b3612144f6c741738d
python3 -B "$previous/audit-complete-semantics.py" candidate.dat candidate.json "$here/chain.json"
node "$here/audit-roots-nine.mjs" candidate.dat candidate.json frozen.bin "$here/chain.json"
python3 -B "$here/bulk-nine.py"
node "$here/bulk-nine.mjs"
node "$here/guard-nine-chain.mjs" "$here/chain.json" guards.json
python3 -B - <<'PY'
import json
from pathlib import Path
g=json.loads(Path('guards.json').read_text())
assert len(g)==103 and all(x['pass'] for x in g)
PY
if [[ "${1:-}" == "--raw-guard" ]]; then
  python3 -B "$here/roots-to-guards.py" "$here/chain.json" | while read -r l r v; do
    node "$here/guard-raw-rational.mjs" 313,312131213 "$l" "$r" 14 "$v"
  done
elif [[ "${1:-}" != "" ]]; then
  exit 2
fi
"${CXX:-c++}" -std=c++17 -O3 "$previous/audit-direct.cpp" -o audit
pids=()
for a in 0 150 300 450 600 750; do
  ./audit candidate.dat frozen.bin "$a" "$((a+150))" >"slice-$a.log" 2>&1 &
  pids+=("$!")
done
failed=0
for p in "${pids[@]}";do wait "$p"||failed=1;done
for a in 0 150 300 450 600 750;do tail -n 1 "slice-$a.log";done
test "$failed" = 0
python3 -B - <<'PY'
import json
from pathlib import Path
xs=[json.loads(p.read_text().splitlines()[-1]) for p in Path('.').glob('slice-*.log')]
assert sorted(tuple(x['geometry_range']) for x in xs)==[(i,i+150) for i in range(0,900,150)]
assert all(x['passed'] and x['failed_cells']==0 for x in xs)
assert sum(x['adopted_rows'] for x in xs)==6545435
print(json.dumps(dict(verified=True,geometries=900,adopted_rows=6545435,interval=["4.468395306","4.47197"])))
PY
