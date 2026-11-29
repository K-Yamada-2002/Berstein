#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
src="$here/src"
mode=${1:-}
case "$mode" in ""|--local-only) ;; *) echo "Usage: verify.sh [--local-only]" >&2; exit 2;; esac
python3 -B "$repo/scripts/check_upstream.py"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
BANS=1313,21312,311131213,312131113,3131,131212131
python3 -B "$src/generate-selective.py" base "$BANS" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 > generation.log
python3 -B "$src/bands-atomic.py" base atom
python3 -B "$src/add-balanced.py" atom candidate 3/2
cat "$here"/adopted.bits.xz.b64.part-* > adopted.bits.xz.b64
python3 -B "$src/pack.py" unpack adopted.bits.xz.b64 adopted.bin fa8261bc0b8f3a305010db584f4acea02e12716bbc811fd9fb264985a837a63f
sha256sum -c "$here/frozen-pins.log"
python3 -B "$src/audit-input-unfolded.py" candidate.dat candidate.json
node "$src/audit-root-families.mjs" candidate.dat candidate.json adopted.bin "$here/chain.json" 437367679/100000000 437373/100000 111321/121331
python3 -B "$src/guard-finite.py" "$BANS" 20 437367679/100000000 111321/121331
python3 -B "$src/pad-live-ternary.py"
cmp padding-map.json "$here/padding-map.json"
if [[ "$mode" == --local-only ]]; then
  echo 'Input, physical root and guard only; recursive closure was not replayed.'
  exit 0
fi
"${CXX:-c++}" -std=c++17 -O3 "$src/audit-closure.cpp" -o audit
jobs=${AUDIT_JOBS:-8}
[[ "$jobs" =~ ^[1-9][0-9]*$ ]]
export LC_ALL=C
seq 0 180 3420 | xargs -P "$jobs" -I{} bash -c '
  a=$1; b=$((a+180))
  ./audit candidate.dat adopted.bin "$a" "$b" adopted.bin >"slice-$a.log" 2>&1
  tail -n1 "slice-$a.log"
' _ '{}'
python3 -B - <<'PY'
import json
from pathlib import Path
R=[json.loads(x.read_text().splitlines()[-1]) for x in Path('.').glob('slice-*.log')]
assert sorted(r['geometry_range'] for r in R)==[[i,i+180] for i in range(0,3600,180)]
assert all(r['passed'] and r['failed_cells']==0 for r in R)
assert sum(r['adopted_rows'] for r in R)==23754172
print(json.dumps(dict(verified=True,geometries=3600,adopted_rows=23754172,interval=['4.37367679','4.37373'])))
PY
