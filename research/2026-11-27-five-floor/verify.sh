#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
ref=$(cd -- "$here/../2026-11-26-atomic-floor" && pwd)
nine=$(cd -- "$here/../2026-11-27-nine-floor" && pwd)
python3 -B "$repo/scripts/check_upstream.py"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
python3 -B "$ref/generate.py" base 313,31213 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10
python3 -B "$ref/bands-atomic.py" base atomic
python3 -B "$ref/add-balanced.py" atomic candidate 3/2
printf '%s  %s\n' b144804dc5a12358a691232df770e7856831a931d80947fbe70724267ec78920 candidate.dat | sha256sum -c -
python3 -B "$ref/pack.py" unpack "$here/adopted.bits.xz.b64" frozen.bin aed65dcb1b694fd7fab78da642207473898bcd78685585fa8d2806e16099b58c
node "$here/audit-roots-next.mjs" candidate.dat candidate.json frozen.bin "$here/grouped-roots.json"
python3 -B - "$here/grouped-roots.json" <<'PY'
import json,sys
from pathlib import Path
a=json.loads(Path(sys.argv[1]).read_text())
assert len(a['chain'])==7
a['chain']=[x[:8] for x in a['chain']]
Path('roots-semantics.json').write_text(json.dumps(a))
PY
python3 -B "$ref/audit-complete-semantics.py" candidate.dat candidate.json roots-semantics.json
node "$here/bulk-five.mjs"
python3 -B "$here/bulk-five.py"
node "$here/guard-five-chain.mjs" roots-semantics.json guard.json
python3 -B - <<'PY'
from pathlib import Path
import json
g=json.loads(Path('guard.json').read_text())
assert len(g)==7 and all(r['pass'] for r in g)
PY
python3 -B "$nine/roots-to-guards.py" roots-semantics.json | while read -r a b q; do
  node "$nine/guard-raw-rational.mjs" 313,31213 "$a" "$b" 14 "$q"
done
"${CXX:-c++}" -std=c++17 -O3 "$ref/audit-direct.cpp" -o audit
pids=()
for a in 0 81 162 243 324 405;do
 b=$((a+81)); if ((b>484)); then b=484; fi
 ./audit candidate.dat frozen.bin "$a" "$b" >"slice-$a.log" 2>&1 &
 pids+=("$!")
done
failed=0
for p in "${pids[@]}";do wait "$p"||failed=1;done
for a in 0 81 162 243 324 405;do tail -n 1 "slice-$a.log";done
test "$failed" = 0
python3 -B - <<'PY'
from pathlib import Path
import json
a=[json.loads(x.read_text().splitlines()[-1]) for x in Path('.').glob('slice-*.log')]
assert sorted(x['geometry_range'] for x in a)==[[i,min(i+81,484)] for i in range(0,484,81)]
assert all(x['passed'] and x['failed_cells']==0 for x in a)
assert sum(x['adopted_rows'] for x in a)==3485816
print(json.dumps(dict(verified=True,geometries=484,adopted_rows=3485816,interval=["4.46467619","4.468395306"])))
PY
