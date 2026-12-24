#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
export BERSTEIN_RESEARCH="$BERSTEIN_REPO/research"
here=$(dirname "$(realpath "$0")")
out=$(realpath -m "$2")
test ! -e "$out"
mkdir -p "$out/X419"
cd "$out"
cp "$here/source"/{build_product_general.py,shape_mask.py,newX.json} .
cp "$here/source"/{audit.py,audit-shape.py} X419/
python3 -B build_product_general.py "$BERSTEIN_RESEARCH/2026-12-20-width/hazel.json" newX.json X419 419 208 > build.log
python3 -B shape_mask.py X419 16 6 > X419/shape-summary.json
python3 -B X419/audit.py > X419/audit.json
python3 -B X419/audit-shape.py X419/chart X419/shape.mask X419/state-map.json > X419/shape-audit.json
B=$(python3 -c 'import json;print(",".join(json.load(open("newX.json"))["bans"]))')
T=13474/3125
# 4.31168 as exact rational, not a rounded spelling.
test "$(python3 -c 'from fractions import Fraction as F;print(F("4.31168"))')" = "$T"
python3 -B -S "$BERSTEIN_RESEARCH/2026-12-04-finite-guard/finite-guard.py" "$T" 24 111111/1231 "$B" > X419/guard-24-python.json
node "$BERSTEIN_RESEARCH/2026-12-04-finite-guard/check-directed.mjs" "$T" 24 111111/1231 "$B" > X419/guard-24-node.json
(cd X419;sha256sum -c "$here/receipts/input.sha256")
for f in "$here/receipts"/*;do
 n=$(basename "$f");test "$n" = input.sha256 || cmp "$f" "X419/$n"
done
echo 'X419 product, exact old-envelope binding, shape support and guard receipts matched.'
