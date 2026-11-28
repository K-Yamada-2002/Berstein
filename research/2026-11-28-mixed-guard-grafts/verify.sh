#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
ref="$repo/research/2026-11-26-atomic-floor"
prior="$repo/research/2026-11-27-mixed-floor"
sem="$repo/research/2026-11-27-seven-floor/audit-semantics-seven.py"
python3 -B "$repo/scripts/check_upstream.py"
if [[ ${1:-} = --full ]]; then
  bash "$prior/verify.sh"
elif [[ $# -ne 0 ]]; then
  echo "usage: $0 [--full]" >&2; exit 2
fi
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
sed "s/('1221','1332')]/('1221','1332'),('12','12'),('11','132'),('11','133')]/" "$ref/generate.py" > generate-root.py
BAN=1313,3131,21312
R=14
FLOOR=54714948/12500000
TOP=1751/400
ROOTS=111133/133211,111132/133213,111132/13321
python3 -B generate-root.py base "$BAN" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10
python3 -B "$ref/bands-atomic.py" base atomic
python3 -B "$ref/add-balanced.py" atomic candidate 3/2
echo '30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2  candidate.dat' | sha256sum -c -
python3 -B "$ref/pack.py" unpack "$prior/adopted.bits.xz.b64" frozen.bin 0f86154d2aa6a1986dc32e637b53506e845aac1bcba2aecdafe90aefacd33d93
python3 - "$prior/verification.json" "$here/lower-chain.json" <<'PY'
from hashlib import sha256
from pathlib import Path
import json,sys
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="046ce265f2fc019dfaff46183fb7d927cd299d2f3249331eb86b2253b066af16"
r=json.loads(raw)
assert r["input_sha256"]=="30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2"
assert r["mask_sha256"]=="0f86154d2aa6a1986dc32e637b53506e845aac1bcba2aecdafe90aefacd33d93"
q=r["independent_shards"]
assert all(s["passed"] and s["failed_cells"]==0 for s in q)
assert [s["geometry_range"] for s in q]==[[j,min(j+113,676)] for j in range(0,676,113)]
assert sum(s["adopted_rows"] for s in q)==4644327
assert sum(s["endpoint_tests"] for s in q)==5558342299
roots=json.loads(Path(sys.argv[2]).read_bytes())
roots["chain"]=[item[:8] for item in roots["chain"]]
Path("roots-semantics.json").write_text(json.dumps(roots))
PY
node "$prior/audit-root-families.mjs" candidate.dat candidate.json frozen.bin "$here/lower-chain.json" "$FLOOR" "$TOP" "$ROOTS"
python3 -B "$sem" candidate.dat candidate.json roots-semantics.json
for p in ${ROOTS//,/ }; do
  node "$prior/guard-raw-general.mjs" "$BAN" "${p%/*}" "${p#*/}" "$R" "$FLOOR"
done
python3 -B "$here/guard-independent.py" "$FLOOR" "$R" ${ROOTS//,/ }
node "$prior/pad-dfa.mjs" "$BAN"
echo 'Verified added physical interval [4.37719584,4.3775] using the identical closed #39 graph.'
