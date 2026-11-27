#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
ref="$repo/research/2026-11-26-atomic-floor"
prior="$repo/research/2026-11-27-seven-floor"
python3 -B "$repo/scripts/check_upstream.py"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
GEN="$ref/generate.py"
sed "s/('1221','1332')]/('1221','1332'),('12','12'),('11','132'),('11','133')]/" "$GEN" > generate-root.py
BAN=1313,3131,21312
ROOTS=12/12,11/132,11/133
python3 -B generate-root.py base "$BAN" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10
python3 -B "$ref/bands-atomic.py" base atomic
python3 -B "$ref/add-balanced.py" atomic candidate 3/2
echo '30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2  candidate.dat' | sha256sum -c -
MASK_SHA=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["mask_sha256"])' "$here/verification.json")
python3 -B "$ref/pack.py" unpack "$here/adopted.bits.xz.b64" frozen.bin "$MASK_SHA"
node "$here/audit-root-families.mjs" candidate.dat candidate.json frozen.bin "$here/grouped-roots.json" 1751/400 444537/100000 "$ROOTS"
python3 - "$here/grouped-roots.json" <<'PY'
import json,sys
from pathlib import Path
a=json.loads(Path(sys.argv[1]).read_text())
a['chain']=[x[:8] for x in a['chain']]
Path('roots-semantics.json').write_text(json.dumps(a))
PY
python3 -B "$prior/audit-semantics-seven.py" candidate.dat candidate.json roots-semantics.json
for p in ${ROOTS//,/ }; do
  node "$here/guard-raw-general.mjs" "$BAN" "${p%/*}" "${p#*/}" 8 1751/400
done
node "$here/pad-dfa.mjs" "$BAN"
node "$here/mixed-finite.mjs"
"${CXX:-c++}" -std=c++17 -O3 "$ref/audit-direct.cpp" -o audit
pids=()
for a in 0 113 226 339 452 565;do
 b=$((a+113)); if ((b>676)); then b=676; fi
 ./audit candidate.dat frozen.bin "$a" "$b" >"slice-$a.log" 2>&1 &
 pids+=("$!")
done
failed=0
for p in "${pids[@]}";do wait "$p"||failed=1;done
for a in 0 113 226 339 452 565;do tail -n 1 "slice-$a.log";done
test "$failed" = 0
python3 - "$here/verification.json" <<'PY'
import json,sys
from pathlib import Path
e=json.load(open(sys.argv[1]))
a=[json.loads(x.read_text().splitlines()[-1]) for x in Path('.').glob('slice-*.log')]
assert sorted(x['geometry_range'] for x in a)==[[i,min(i+113,676)] for i in range(0,676,113)]
assert all(x['passed'] and x['failed_cells']==0 for x in a)
assert sum(x['adopted_rows'] for x in a)==e['adopted_rows']
print(json.dumps(dict(verified=True,geometries=676,adopted_rows=e['adopted_rows'],interval=['4.3775','4.44537'])))
PY
