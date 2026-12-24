#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
here=$(dirname "$(realpath "$0")")
out=$(realpath -m "$2")
test ! -e "$out";mkdir -p "$out";cd "$out"
base="$BERSTEIN_REPO/research/2026-12-24-wave-excursions/source"
cp "$base"/{switch_graph.py,finite_type.py,sft_envelope.py,exact_cap.py,config.json,safe-envelope-9-sym.json} .
cp "$here/source"/*.py "$here/receipts/hazel-cap.json" .
python3 -B shorter-asymmetric.py > shorter-asymmetric.jsonl
cmp shorter-asymmetric.jsonl "$here/receipts/shorter-asymmetric.jsonl"
echo 'All shortest asymmetric boundary-case checks matched.'
