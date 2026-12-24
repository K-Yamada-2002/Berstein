#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
here=$(dirname "$(realpath "$0")")
out=$(realpath -m "$2")
test ! -e "$out"
mkdir -p "$out"
base="$BERSTEIN_REPO/research/2026-12-24-wave-excursions/source"
cp "$base"/{switch_graph.py,finite_type.py,sft_envelope.py,exact_cap.py,config.json,safe-envelope-9-sym.json} "$out/"
cp "$here/source"/*.py "$out/"
cp "$here/receipts"/{scan.jsonl,deeper.jsonl,hazel-cap.json} "$out/"
cd "$out"
python3 -B chain.py > chain.jsonl
python3 -B chain-independent.py > chain-independent.jsonl
python3 -B formula.py > formula.json
python3 - "$here" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])/'receipts'
for name in ('chain.jsonl','chain-independent.jsonl'):
 a,b=[list(map(json.loads,x.read_text().splitlines()))for x in (Path(name),p/name)];assert a==b,name
assert json.loads(Path('formula.json').read_text())==json.loads((p/'formula.json').read_text())
print('All extended contextual classifications, independent active-prefix DP, exact cap formula and finite proof ingredients matched.')
PY
