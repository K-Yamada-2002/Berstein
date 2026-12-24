#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
out=$(realpath -m "$2")
here=$(dirname "$(realpath "$0")")
mkdir -p "$out"
cp "$here"/source/* "$out/"
cd "$out"
python3 -B build_compact.py
python3 -B compact_audit.py > compact-exact.jsonl
python3 -B raw_compact.py > compact-raw.jsonl
for id in 33 72; do
 mkdir -p "compact$id"
 cp config.json candidates.py "compact$id/"
 cp "compact-$id.json" "compact$id/safe-envelope-9-sym.json"
 if [ "$id" = 33 ]; then sed -i "s/threshold=F('4.3101')/threshold=F('4.3113')/" "compact$id/candidates.py"; fi
 python3 -B "compact$id/candidates.py" > "compact$id/candidates.log"
done
python3 - "$here" <<'PY'
import json,sys
from pathlib import Path
h=Path(sys.argv[1])/'receipts';p=Path('.')
def lines(f):return list(map(json.loads,f.read_text().splitlines()))
def read(f):return json.loads(f.read_text())
a,b=lines(p/'compact-exact.jsonl'),lines(h/'compact-exact.jsonl');assert len(a)==len(b)==4
for x,y in zip(a,b):
 keys=('id','old_in_new','excursion_in_new','new_in_old','strict_witness','reversal_closed') if 'id'in x else ('label','states','strict_edges','tied_edges','max_expression','cap_lower','cap_upper')
 assert all(x[k]==y[k]for k in keys),(x,y)
assert lines(p/'compact-raw.jsonl')==lines(h/'compact-raw.jsonl')
for id in (33,72):
 assert read(p/f'compact-{id}.json')==read(h/f'compact-{id}.json')
 for f in (h/f'compact{id}').glob('*.json'):
  assert read(p/f'compact{id}'/f.name)==read(f),f.name
print('Compact excursion cap, strict inclusion, guards and bindings all matched.')
PY
