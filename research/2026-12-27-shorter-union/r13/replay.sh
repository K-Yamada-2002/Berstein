#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
src=$(CDPATH= cd -- "$here/../.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/r13"
cp "$here/../union26.json" "$work/union26.json"
for f in search.py refine.py audit13.py union13.json bridge.py; do cp "$here/$f" "$work/r13/"; done
python3 -BS "$work/r13/search.py" "$src" "$work/union26.json"
cmp "$here/results.json" "$work/r13/results.json"
python3 -BS "$work/r13/refine.py" "$src"
cmp "$here/refined.json" "$work/r13/refined.json"
python3 -BS "$work/r13/audit13.py" "$src" > "$work/r13/audit13.json"
cmp "$here/audit13.json" "$work/r13/audit13.json"
GUARD_SHARP=1 ROOT_TOP=4.31181 ROOT_MIN=4.31167 python3 -BS "$src/2026-12-26-hazel-union-r11/prepare.py" "$work/r13/union13.json" "$work/root" 160 128 1 23
python3 -BS "$work/r13/bridge.py" "$work/root"
python3 -BS "$src/2026-12-26-hazel-union-r11/audit-root.py" "$work/root" > "$work/root-audit.json"
python3 - "$here" "$work" <<'PY'
from pathlib import Path
import json,sys
h,w=map(Path,sys.argv[1:])
r=json.load(open(w/'root/roots.json'));r.pop('source')
a=json.load(open(w/'root-audit.json'));a.pop('candidate')
assert r==json.load(open(h/'roots.json'))
assert a==json.load(open(h/'root-audit.json'))
print('PASS all R13 physical roots and noncentral guards')
PY
