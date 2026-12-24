#!/usr/bin/env bash
# Run with pinned Berstein checkout or a successor retaining the same chart/verify source.
set -euo pipefail
repo=$(realpath "$1")
out=$(realpath -m "$2")
here=$(dirname "$(realpath "$0")")
mkdir -p "$out"
python3 -B "$here/prepare.py" "$repo" "$out"
(cd "$out"; sha256sum -c "$here/receipts/input.sha256")
g++ -O3 -std=c++17 -I "$repo/research/2026-12-20-width" "$here/source/outer_filter.cpp" -o "$out/filter"
g++ -O3 -std=c++17 "$here/source/independent_outer.cpp" -lgmpxx -lgmp -o "$out/audit"
g++ -O3 -std=c++17 -I "$repo/research/2026-12-20-width" "$here/source/root_points.cpp" -o "$out/points"
for d in alternate13 mixed7_13; do
  if [ "$d" = alternate13 ]; then n=10; else n=6; fi
  "$out/filter" "$out/$d/chart" "$out/$d/full.rows" 3 "$out/$d/outer.rows" "$n" >"$out/$d/filter.json"
  "$out/audit" "$out/$d/chart" "$out/$d/full.rows" "$out/$d/outer.rows" 3 "$n" >"$out/$d/audit.json"
  python3 - "$here" "$out" "$d" <<'PY'
import json,sys
from pathlib import Path
here,out,d=sys.argv[1:]
for actual,expected in [('filter','outer3'),('audit','independent3')]:
 a=json.loads(Path(out,d,actual+'.json').read_text())
 b=json.loads(Path(here,'receipts',d+'-'+expected+'.json').read_text())
 a.pop('elapsed');b.pop('elapsed');assert a==b,(d,actual,a,b)
 print(d,actual,a)
PY
done
"$out/points" "$out/mixed7_13/chart" "$out/mixed7_13/full.rows" 925794 188 2 1 1 32 12 10000000 65536 >"$out/witness-points.json"
python3 -B "$here/source/audit_point.py" "$out/mixed7_13/chart" 925794 188 785492140036 440409453827 277618088122 12332754/12582912 6 6 >"$out/witness.json"
python3 - "$out" "$here" <<'PY'
import sys,json
from pathlib import Path
o,h=sys.argv[1:]
p=json.loads(Path(o,'witness-points.json').read_text());assert not p['incomplete'] and p['missing']==771 and p['witness']=='12332754/12582912'
a=json.loads(Path(o,'witness.json').read_text());b=json.loads(Path(h,'receipts','mixed-nearest-audit.jsonl').read_text().splitlines()[1]);assert a==b and a['containing']==0
print('independent witness:',a)
PY
