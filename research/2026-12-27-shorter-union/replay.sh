#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
src=$(CDPATH= cd -- "$here/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for f in discover.py optimize.py audit_shorter.py union26.json bridge.py; do cp "$here/$f" "$work/"; done
python3 -BS "$work/discover.py" "$src"
for k in 6 7 8 9 10; do cmp "$here/L$k.json" "$work/L$k.json"; done
python3 -BS "$work/optimize.py" "$src"
cmp "$here/optimized.json" "$work/optimized.json"
python3 -BS "$work/audit_shorter.py" "$src" > "$work/independent.json"
cmp "$here/independent.json" "$work/independent.json"
GUARD_SHARP=1 ROOT_TOP=4.31181 ROOT_MIN=4.31167 python3 -BS "$src/2026-12-26-hazel-union-r11/prepare.py" "$work/union26.json" "$work/root" 160 128 1 23
python3 -BS "$work/bridge.py" "$work/root"
python3 -BS "$src/2026-12-26-hazel-union-r11/audit-root.py" "$work/root" > "$work/root-audit.json"
python3 - "$here" "$work" <<'PY'
from pathlib import Path
import json,sys
h,w=map(Path,sys.argv[1:])
r=json.load(open(w/'root/roots.json'));r.pop('source')
a=json.load(open(w/'root-audit.json'));a.pop('candidate')
assert r==json.load(open(h/'roots.json'))
assert a==json.load(open(h/'root-audit.json'))
print('PASS all 64 physical roots and noncentral guards')
PY
