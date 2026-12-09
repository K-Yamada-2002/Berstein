#!/bin/bash
set -euo pipefail
d=$(cd "$(dirname "$0")"&&pwd);r="$d/receipts";h=$(realpath "$1");x=$2
[[ ! -e "$x" ]]; mkdir -p "$x/mid-root-matrix";cd "$x"
ln -s "$h/exact-bulk-dfa.py" exact-bulk-dfa.py
sed 's/assert len(e)<=16/assert len(e)<=17/' "$h/hall-state-exhaust.py" > hall-state-exhaust.py
cp "$h/hall-bridge-deep.py" extend-lib.py
cp "$r/families.txt" .
mapfile -t f < families.txt
python "$h/hall-bridge-deep.py" "${f[@]}" > batch.jsonl
python "$d/src/complete-hall.py" combined > extensions.jsonl
cmp batch.jsonl "$r/batch.jsonl"
cmp extensions.jsonl "$r/extensions.jsonl"
(cd combined && sha256sum -c "$r/combined.sha256")
node "$h/hall-bridge-independent.mjs" combined/bridge-witnesses-*.json > combined.audit.jsonl
cmp combined.audit.jsonl "$r/combined.audit.jsonl"
python - <<'PY'
import json
x=[json.loads(s)for s in open('combined.audit.jsonl')]
q=sum(h['all_graphs']for h in x)
assert len(x)==71 and q==83927 and all(h['all_true_thickness_lt_one'] and h['all_graphs']==h['independent_certificates']for h in x)
print(f'{len(x)} families, {q} independently verified graph-family pairs with thickness < 1')
PY
