#!/bin/bash
set -euo pipefail
d="$(cd "$(dirname "$0")" && pwd)"
w=$(mktemp -d)
for mode in normal long extend deep exit; do
  printf '%s\n' "$mode"
  python3 -BS "$d/prepare.py" "$w/$mode" "$mode"
  for q in check inspect; do
    g++ -Wall -Wextra -std=c++17 -O2 -fsanitize=undefined -fno-sanitize-recover=all "$w/$mode/$q.cpp" -o "$w/$mode/$q"
  done
  "$w/$mode/check" --recipes < "$d/data/$mode.txt" | "$w/$mode/inspect" "$d/data/$mode.txt"
done
python3 -BS "$d/union.py"
