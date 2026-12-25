#!/usr/bin/env bash
set -euo pipefail
H=$(realpath "$(dirname "$0")");W=$(realpath -m "$1")
R=$(realpath "$2")/research
test ! -e "$W";mkdir -p "$W";cd "$W"
cp "$H/receipts/X.json" .
cp "$H/source/"* .
python -B full_clock_post.py X.json X-m2.graph --memory 2 --cap .04 --partial-cap .04 --depth 2 --digits 8
python -B full_clock_language_audit.py X.json X-m2.graph | diff -u "$H/receipts/X-m2.audit.json" -
python -B feedback_clock.py X-m2.graph X-feedback.graph --extra 0 --digits 9 >/dev/null
python -B bounded_feedback.py X-m2.graph X-feedback6.graph --extra 1 --digits 8 --return-limit 6 >/dev/null
python -B bounded_feedback.py X-m2.graph X-feedback8.graph --extra 1 --digits 8 --return-limit 8 >/dev/null
python -B bounded_feedback.py X-m2.graph X-short6.graph --extra 0 --digits 8 --return-limit 6 >/dev/null
for v in X-feedback X-feedback6 X-feedback8 X-short6;do
 python -B feedback_audit.py X-m2.graph "$v.graph" "$v.graph.json" X.json | diff -u "$H/receipts/$v.audit.json" -
 cmp "$v.graph.json" "$H/receipts/$v.graph.json"
done
sha256sum -c "$H/receipts/graph-sha256.txt"
cmp X-m2.graph.json "$H/receipts/X-m2.graph.json"
python - <<'PY'
from pathlib import Path
A,Q,Z=22,16,192
Path('full.mask').write_bytes(f'{A} {Q} {Z} 0.10\n'.encode()+b'\1'*(2*A*A*Q*Z))
PY
python -B roots.py X-feedback.graph full.mask X.json 4.31168 4.3118925 --depth 12 --limit 10 | diff -u "$H/receipts/roots.json" -
bans=$(python -c 'import json;print(",".join(json.load(open("X.json"))["bans"]))')
python -B "$R/2026-12-04-finite-guard/finite-guard.py" 4.31168 24 11221222/12111222 "$bans" | diff -u "$H/receipts/guard-python.json" -
node "$R/2026-12-04-finite-guard/check-directed.mjs" 13474/3125 24 11221222/12111222 "$bans" | diff -u "$H/receipts/guard-node.json" -
