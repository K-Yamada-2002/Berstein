#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
here=$(dirname "$(realpath "$0")")
out=$(realpath -m "$2")
test ! -e "$out"
mkdir -p "$out"
base="$BERSTEIN_REPO/research/2026-12-24-wave-excursions/source"
cp "$base"/{switch_graph.py,finite_type.py,sft_envelope.py,exact_cap.py,config.json,safe-envelope-9-sym.json} "$out/"
cp "$here/source"/*.py "$out/"
cp "$here/receipts/hazel-cap.json" "$out/"
cd "$out"
python3 -B asymmetric.py > asymmetric.jsonl
cmp asymmetric.jsonl "$here/receipts/asymmetric.jsonl"
echo 'All asymmetric caps, independent active-prefix DP, strict inclusion, and length obstruction checks matched.'
