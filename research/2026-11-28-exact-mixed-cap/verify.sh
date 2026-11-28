#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
ref="$repo/research/2026-11-26-atomic-floor"
prior="$repo/research/2026-11-27-mixed-floor"
new="$repo/research/2026-11-28-mixed-guard-grafts"
python3 -B "$repo/scripts/check_upstream.py"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
sed "s/('1221','1332')]/('1221','1332'),('12','12'),('11','132'),('11','133')]/" "$ref/generate.py" > generate-root.py
BAN=1313,3131,21312
ROOTS=111133/133211,111132/133213,111132/13321
python3 -B generate-root.py base "$BAN" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10
python3 -B "$ref/bands-atomic.py" base atom
python3 -B "$ref/add-balanced.py" atom candidate 3/2
echo '30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2  candidate.dat' | sha256sum -c -
python3 -B "$ref/pack.py" unpack "$prior/adopted.bits.xz.b64" frozen.bin 0f86154d2aa6a1986dc32e637b53506e845aac1bcba2aecdafe90aefacd33d93
node "$prior/audit-root-families.mjs" candidate.dat candidate.json frozen.bin "$here/beta-chain.json" 4377195833/1000000000 1751/400 "$ROOTS"
node "$prior/pad-dfa.mjs" "$BAN"
python3 -B "$here/exact-background.py" > background.json
GUARD_BELLMAN=1 python3 -B "$here/guard-bellman.py" "$BAN" ${ROOTS//,/ } > guard.jsonl
python3 - "$prior/verification.json" <<'PY'
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json,sys
prior=Path(sys.argv[1]).read_bytes()
assert sha256(prior).hexdigest()=="046ce265f2fc019dfaff46183fb7d927cd299d2f3249331eb86b2253b066af16"
bg=json.load(open("background.json"))
assert bg["formula"]==["0","6/53",1495] and bg["nodes"]==2829
rows=[json.loads(x) for x in open("guard.jsonl")]
assert [x["root"] for x in rows]==[["111133","133211"],["111132","133213"],["111132","13321"]]
assert all(x["radicals"]==["0",[[1495,"6/53"]]] for x in rows)
assert F("4.377195833")**2*53**2 < 36*1495 < F("4.37719583303")**2*53**2
print(json.dumps({"background":bg,"guards":rows}))
print("Verified full marked coverage above the exact competing guard beta=6sqrt(1495)/53.")
PY
