#!/usr/bin/env bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd)
cd "$D"
for spec in "9 4.275 9" "10 4.275 10" "10 4.269 10-low" "10 4.268763 10-sharp"; do
  read -r length cap suffix <<<"$spec"
  python3 -B audit_local.py "opt-$length-$cap.json.xz" | diff -u "audit-$suffix.json" -
done
echo "Raw-DFA maxima, witness lattice coverage and growth brackets passed."
