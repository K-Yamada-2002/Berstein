#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
here=$(dirname "$(realpath "$0")")
out=$(realpath -m "$2")
test ! -e "$out"
mkdir -p "$out/maximal255" "$out/Y13"
base="$BERSTEIN_REPO/research/2026-12-24-wave-excursions/source"
cp "$base"/{switch_graph.py,finite_type.py,sft_envelope.py,exact_cap.py,config.json,safe-envelope-9-sym.json} "$out/"
cp "$here/source"/{scan.py,exact-result.py,independent.cpp,relax-deeper.py,deeper-audit.py} "$out/"
cp "$here/receipts/X.json" "$out/maximal255/safe-envelope-9-sym.json"
cp "$here/source/candidates.py" "$out/Y13/"
cp "$out/config.json" "$out/Y13/"
cd "$out"
python3 -B relax-deeper.py > deeper.jsonl
g++ -std=c++17 -O3 independent.cpp -o independent
python3 -B deeper-audit.py > deeper-independent.jsonl
python3 -B - <<'PY'
import json
from pathlib import Path
r=next(x for x in map(json.loads,Path('deeper.jsonl').read_text().splitlines())if x['type']=='max')
Path('Y13/safe-envelope-9-sym.json').write_text(json.dumps(dict(n=max(map(len,r['bans'])),symmetric=True,bans=r['bans']),indent=2))
PY
(cd Y13;python3 -B candidates.py > candidate.log)
python3 - "$here" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])/'receipts'
for name in ('deeper.jsonl','deeper-independent.jsonl'):
 a,b=[list(map(json.loads,x.read_text().splitlines()))for x in (Path(name),p/name)];assert a==b,name
assert Path('deeper-independent-input.txt').read_bytes()==(p/'deeper-independent-input.txt').read_bytes()
for name in ('deeper-exact.json',):
 assert json.loads(Path(name).read_text())==json.loads((p/name).read_text()),name
assert json.loads(Path('Y13/safe-envelope-9-sym.json').read_text())==json.loads((p/'Y.json').read_text())
for f in p.glob('guard*.json'):
 assert json.loads((Path('Y13')/f.name).read_text())==json.loads(f.read_text()),f.name
print('All 13-local contextual classification, exact cap, independent raw graph checks, memory obstruction and guards matched.')
PY
