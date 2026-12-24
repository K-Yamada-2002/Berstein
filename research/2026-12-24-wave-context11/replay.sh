#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
here=$(dirname "$(realpath "$0")")
out=$(realpath -m "$2")
test ! -e "$out"
mkdir -p "$out/maximal255"
base="$BERSTEIN_REPO/research/2026-12-24-wave-excursions/source"
cp "$base"/{switch_graph.py,finite_type.py,sft_envelope.py,exact_cap.py,config.json,safe-envelope-9-sym.json} "$out/"
cp "$here/source"/{scan.py,exact-result.py,independent.cpp,independent.py,max10.py} "$out/"
cp "$here/source/candidates.py" "$out/maximal255/"
cp "$out/config.json" "$out/maximal255/"
cd "$out"
python3 -B scan.py > scan.jsonl
python3 -B exact-result.py > exact-result.jsonl
python3 -B - <<'PY'
import json
from pathlib import Path
r=next(x for x in map(json.loads,open('scan.jsonl'))if x['type']=='max' and x['u']=='211213112')
Path('maximal255/safe-envelope-9-sym.json').write_text(json.dumps(dict(n=max(map(len,r['bans'])),symmetric=True,bans=r['bans']),indent=2))
PY
g++ -std=c++17 -O3 independent.cpp -o independent
python3 -B independent.py > independent.jsonl
python3 -B max10.py
(cd maximal255;python3 -B candidates.py > candidate.log)
read p q < "$here/receipts/point-args.txt"
cp "$here/receipts/point-bans.txt" .
python3 -B "$BERSTEIN_REPO/research/2026-12-24-local-gap-427/audit_point.py" "$p" "$q" 4.311828923739909208905127 4.3118997824499431300111733 point-bans.txt > point.json
python3 - "$here" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])/'receipts'
for name in ('scan.jsonl','exact-result.jsonl','independent.jsonl'):
 a,b=[list(map(json.loads,x.read_text().splitlines()))for x in (Path(name),p/name)];assert a==b,name
for name in ('hazel-cap.json','max10.json','point.json'):
 assert json.loads(Path(name).read_text())==json.loads((p/name).read_text()),name
for f in p.glob('guard*.json'):
 assert json.loads((Path('maximal255')/f.name).read_text())==json.loads(f.read_text()),f.name
assert json.loads(Path('maximal255/safe-envelope-9-sym.json').read_text())==json.loads((p/'safe-envelope-9-sym.json').read_text())
assert Path('independent-input.txt').read_bytes()==(p/'independent-input.txt').read_bytes()
print('All exact contextual classifications, cap expressions, raw graph queries, guards and point checks matched.')
PY
