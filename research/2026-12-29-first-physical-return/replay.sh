#!/usr/bin/env bash
set -euo pipefail
p="$(cd "$(dirname "$0")" && pwd)"
d="$p/data";s="$p/source";r="$p/receipts";w="$(mktemp -d)"
trap 'rm -rf "$w"' EXIT
python3 -BS "$s/check_input.py" "$d/four-16-1.5-64.json" "$d/actual-guarded.json" "$d/actual-guarded.in"
python3 -BS "$s/guard_graph.py" "$d/four-16-1.5-64.json" 4.281744192888377 | cmp "$r/f4-guard.json" -
python3 -BS "$s/audit_actual.py" "$d/four-16-1.5-64.json" "$d/four-fast6-at22-23.mask" "$d/actual-guarded.json" | cmp "$r/actual-guard.json" -
g++ -std=c++17 -O3 "$s/brute_actual.cpp" -lgmpxx -lgmp -o "$w/brute"
"$w/brute" "$d/four-16-1.5-64.exact.in" "$d/four-fast6-at22-23.mask" "$d/actual-guarded.in" | cmp "$r/actual-brute10.txt" -
python3 -BS "$s/exact_index.py" "$d/four-16-1.5-64.json" "$d/four-fast6-at22-23.mask" "$d/actual-guarded.json" 12 | cmp "$r/actual-index12.json" -
