#!/usr/bin/env bash
set -euo pipefail
HERE=$(realpath "$(dirname "$0")")
R=$(realpath "$1")
OUT=$(realpath -m "$2")
test ! -e "$OUT"
mkdir -p "$OUT";cd "$OUT"
for k in 7 8 9 10; do
 python3 -B "$HERE/source/make-context.py" "$R" "$k"
 cmp "contexts-$k.json" "$HERE/contexts-$k.json"
 cmp "contexts-$k.txt" "$HERE/contexts-$k.txt"
 python3 -B "$HERE/source/independent-context.py" "contexts-$k.json" chart > "context-audit-$k.json"
 cmp "context-audit-$k.json" "$HERE/context-audit-$k.json"
done
g++ -O3 -std=c++17 "$HERE/source/probe.cpp" -o probe
for k in 7 8; do
 ./probe chart rows "contexts-$k.txt" 5000 "sample$k.tsv" > "sample$k.summary"
 cmp "sample$k.tsv" "$HERE/sample$k.tsv"
 cmp "sample$k.summary" "$HERE/sample$k.summary"
done
echo 'All history classes, maximal filters and local exact row comparisons matched.'
