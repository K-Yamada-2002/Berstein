#!/usr/bin/env bash
set -euo pipefail
HERE=$(realpath "$(dirname "$0")");R=$(realpath "$1");O=$(realpath -m "$2");test ! -e "$O";mkdir -p "$O";cd "$O"
python3 -B "$HERE/source/make-context.py" "$R" 7
python3 -B "$HERE/source/product-context.py" "$R" chart-product 16 1323132113121123132 2313211213112313231
cmp chart-product/map.json "$HERE/receipts/map.json"
python3 -B "$HERE/source/audit-product.py" chart-product . > audit.json
cmp audit.json "$HERE/receipts/independent-audit-fixed.json"
python3 -B "$HERE/source/audit-binding.py" "$R" chart-product > binding.json
cmp binding.json "$HERE/receipts/binding.json"
B=$(python3 - "$R" <<'PY'
import json,sys;print(','.join(json.load(open(sys.argv[1]+'/research/2026-12-20-width/hazel.json'))['bans']+json.load(open('chart-product/map.json'))['bans']))
PY
)
T=215594975681677/50000000000000
python3 -B -S "$R/research/2026-12-04-finite-guard/finite-guard.py" "$T" 24 111111/1231 "$B" > guard-python.json
node "$R/research/2026-12-04-finite-guard/check-directed.mjs" "$T" 24 111111/1231 "$B" > guard-node.json
cmp guard-python.json "$HERE/receipts/guard-python.json";cmp guard-node.json "$HERE/receipts/guard-node.json"
g++ -O3 -std=c++17 "$R/research/2026-12-24-height-local/source/local-check-original.cpp" -o probe
HAZEL_GEOMETRY_MASK="$PWD/chart-product/geometry.mask" WAVE_SHAPE_MASK="$PWD/chart-product/shape.mask" ./probe chart-product/chart chart-product/rows 16 8 <<< '121903 1450' | awk '{print $1,$2,$3}' > root-check.tsv
cmp root-check.tsv "$HERE/receipts/root-check.tsv"
echo 'Asymmetric candidate graph, transferred old cells, all static checks and one-step root pass reproduced; not a closed table.'
