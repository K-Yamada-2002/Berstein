#!/usr/bin/env bash
# Run this inside the scratch output produced by the parent prepare.sh.
# The only write is to scratch. Use the pinned upstream audit.cpp.
set -eu
here=$(cd -- "$(dirname -- "$0")" && pwd)
export PINNED_AUDIT_SRC=${1:?pass absolute path to pinned old/audit.cpp}
[[ -f fast.cpp && -f eleven.dat && -f eleven.json ]]
for s in splice-spectrum incremental-union adaptive-split split-auditor; do
  python3 -B "$here/$s.py"
done
python3 -B "$here/compact-ratios.py" eleven
python3 -B "$here/shape-auditor.py" eleven
python3 -B "$here/shape-union.py" eleven 4 13331 12211 13322 13321 133211
python3 -B "$here/shape-filter-auditor.py"
python3 -B "$here/hybrid.py"
for s in union-search incremental-search split-search offset-search hybrid-search; do
   c++ -std=c++17 -O3 -pthread "$s.cpp" -o "$s"
done
for s in union-audit split-audit shape-audit shape-filter-audit; do
   c++ -std=c++17 -O3 "$s.cpp" -o "$s"
done
