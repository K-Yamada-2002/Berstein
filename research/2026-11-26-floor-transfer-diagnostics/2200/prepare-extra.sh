#!/usr/bin/env bash
# Optional 22 JST branches. Run in a scratch directory already built
# by prepare-2200.sh. The source argument is the unchanged pinned C++ audit.
set -eu
here=$(cd -- "$(dirname -- "$0")" && pwd)
export PINNED_AUDIT_SRC=${1:?pass absolute path to pinned old/audit.cpp}
for s in demand-proof demand-refine polynomial-auditor witness-cache; do
  python3 -B "$here/$s.py"
done
for s in demand-proof demand-refine polynomial-audit; do
  c++ -O3 -std=c++17 "$s.cpp" -o "$s"
done
c++ -std=c++17 -O3 -pthread cache-search.cpp -o cache-search
python3 -B "$here/validate-operations.py"
