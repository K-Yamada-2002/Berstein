#!/bin/bash
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(realpath "$1")
NUMERIC=$(realpath "$2")
BUILD=$(realpath "$3") # fixed hazel-chart and hazel-rows
OUT=$(realpath -m "$4")
mkdir "$OUT"
test "$(git -C "$NUMERIC" rev-parse HEAD)" = 3dc70f67542719cef9f9ceff07a284e932ac3c45
printf '%s  %s\n' 1180ad9f864277c10ce69d16c8a9353ccd4d833d78d2850d276d251176862c57 "$NUMERIC/research/2026-12-20-width/verify.cpp" | sha256sum -c -
python3 - "$REPO" "$NUMERIC" "$OUT" <<'PY'
from pathlib import Path
import sys
r,n,o=map(Path,sys.argv[1:])
s=(r/'research/2026-12-23-guard/both.cpp').read_text()
a='#include "../2026-12-20-width/verify.cpp"'
assert s.count(a)==1 and s.count('if(pass>=6) {')==1
s=s.replace(a,'#include "'+str(n/'research/2026-12-20-width/verify.cpp')+'"').replace('if(pass>=6) {','if(pass>=1) {')
(o/'both-all.cpp').write_text(s)
PY
"${CXX:-c++}" -O3 -std=c++17 "$OUT/both-all.cpp" -o "$OUT/both-all"
"$OUT/both-all" "$BUILD/hazel-chart" "$BUILD/hazel-rows" 24 4 "$OUT/residual-all.txt" > "$OUT/strategy.json" 2> "$OUT/runtime.log"
diff -u "$HERE/strategy.json" "$OUT/strategy.json"
printf '%s  %s\n' 736bba35548bb0cab19538aa07415cb916bc89c08c44e3d826a420f3460a3dd1 "$OUT/residual-all.txt" | sha256sum -c -
test "$(awk '$1>=6' "$OUT/residual-all.txt" | sha256sum | cut -d' ' -f1)" = 84a0460c342271a4a3200a979f2d7547428ebe6635bbd96b3a3f6150e4ffa655
python3 "$HERE/extract-layer.py" "$BUILD/hazel-rows" "$OUT/residual-all.txt" "$OUT/earned1.rows" 1 "$OUT/complete2.ids" > "$OUT/earned1.json"
diff -u "$HERE/earned1.json" "$OUT/earned1.json"
printf '%s  %s\n' 7e181a813af44905cbc411f30474d26f38e5e8166bd5bd9695187b4dd72d7084 "$OUT/earned1.rows" | sha256sum -c -
