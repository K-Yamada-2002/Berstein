#!/bin/bash
set -euo pipefail
d="$(cd "$(dirname "$0")" && pwd)"
repo="$(realpath "$1")"
base="$repo/theory/verified/2026-12-26-recurrent-gap-sieve"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
for mode in shortest pareto; do
 mkdir "$work/$mode"
 cp "$base/compressed-opt.cpp" "$base/graph.hpp" "$d/$mode-test.cpp" "$work/$mode/"
 if [[ $mode == shortest ]]; then patchfile=minimum-strike.patch; else patchfile=pareto-strike.patch; fi
 (cd "$work/$mode"; patch compressed-opt.cpp < "$d/$patchfile"; g++ -O2 -std=c++17 "$mode-test.cpp" -lgmpxx -lgmp -o test; ./test) | tail -n1 | diff -u "$d/$mode-controls.txt" -
done
periodic="$repo/research/2026-12-26-periodic-points"
for name in local427 short80 union431; do
 if [[ $name != union431 ]]; then target=4.270052859; else target=4.311667731; fi
 python3 -BS "$periodic/periodic-audit.py" "$d/$name-period.json" "$target" 50 | diff -u "$d/$name-period-audit.json" -
 python3 -BS "$periodic/periodic-matrix-audit.py" "$d/$name-period.json" "$target" | diff -u "$d/$name-period-matrix.json" -
done
python3 -BS "$d/compare-new.py"
