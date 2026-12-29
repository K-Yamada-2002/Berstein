#!/usr/bin/env bash
set -euo pipefail
p="$(cd "$(dirname "$0")" && pwd)"
base="$1";d="$base/data";s="$p/source";r="$p/receipts";w="$(mktemp -d)"
trap 'rm -rf "$w"' EXIT
eps=1/1000000000000
python3 -BS "$s/robust_input.py" "$d/four-16-1.5-64.json" "$d/actual-guarded.json" "$eps" >"$w/input"
g++ -O3 -std=c++17 "$s/robust_actual.cpp" -lgmpxx -lgmp -o "$w/replay"
"$w/replay" "$d/four-16-1.5-64.exact.in" "$d/four-fast6-at22-23.mask" "$w/input" | cmp "$r/robust-12.txt" -
python3 -BS "$s/interval_index.py" "$d/four-16-1.5-64.json" "$d/four-fast6-at22-23.mask" "$d/actual-guarded.json" "$eps" | cmp "$r/robust-index12.json" -
