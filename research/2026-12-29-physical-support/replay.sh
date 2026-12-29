#!/usr/bin/env bash
set -euo pipefail
p="$(cd "$(dirname "$0")" && pwd)"
d="$p/data";s="$p/source";r="$p/receipts";w="$(mktemp -d)"
trap 'rm -rf "$w"' EXIT
g++ -std=c++17 -O3 "$s/exact_local.cpp" -lgmpxx -lgmp -o "$w/exact"
for n in 3 4; do
  python3 -BS "$s/build_support.py" "$d/four-16-1.5-64.json" "$n" | cmp "$d/support$n.txt" -
  python3 -BS "$s/audit_support.py" "$d/four-16-1.5-64.json" "$d/support$n.txt" "$n" "$d/four-no-return.json" | cmp "$r/support-audit$n.json" -
  "$w/exact" "$d/four-16-1.5-64.exact.in" "$d/four-fast6-at22-23.mask" "$r/local$n.txt" "$w/fail" 1 "$d/support$n.txt" 2>"$w/log"
  cmp "$r/local$n.exact.log" "$w/log"; test ! -s "$w/fail"
  python3 -BS "$s/planes_local.py" "$d/four-16-1.5-64.json" "$d/four-fast6-at22-23.mask" "$r/local$n.txt" "$d/support$n.txt" | cmp "$r/local$n.planes.json" -
done
# Recheck previous 64 no-return witnesses against identical donor if requested.
if [[ "${1:-}" == --full ]]; then
  python3 -BS "$s/no_return_independent.py" "$d/four-16-1.5-64.json" "$d/four-fast6-at22-23.mask" "$d/four-no-return.json"
fi
