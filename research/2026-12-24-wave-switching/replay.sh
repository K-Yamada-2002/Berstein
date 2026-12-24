#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
out=$(realpath -m "$2")
here=$(dirname "$(realpath "$0")")
mkdir -p "$out"
cp "$here"/source/* "$out/"
cd "$out"
python3 -B switch_graph.py > scan.jsonl
python3 -B finite_type.py 9 > finite-type.jsonl
python3 -B sft_envelope.py > sft-envelopes.jsonl
python3 -B exact_cap.py > exact-cap.jsonl
python3 -B independent_switch.py safe-envelope-9-sym.json > raw-audit-with-envelope.jsonl
python3 -B raw_containment.py > raw-containment.json
python3 -B candidates.py > candidates.log
python3 -B - "$here" <<'PY'
import json,sys
from pathlib import Path
here=Path(sys.argv[1])/'receipts';p=Path('.')
def read(f):return json.loads(f.read_text())
def lines(f):return list(map(json.loads,f.read_text().splitlines()))
for name,keys in [('scan.jsonl',('K','nfa_states','edges','lower','upper','safe','witness_exceeds')),('sft-envelopes.jsonl',('n','symmetric','bans','states','edges','lower','upper','safe','unsafe')),('exact-cap.jsonl',('label','states','strict_edges','tied_edges','max_expression','cap_lower','cap_upper')),('raw-audit-with-envelope.jsonl',('vertices','edges','depth','lower','upper','safe','unsafe'))]:
 a,b=lines(p/name),lines(here/name);assert len(a)==len(b)
 for rowA,rowB in zip(a,b):assert all(rowA[k]==rowB[k] for k in keys),(name,rowA,rowB)
assert lines(p/'finite-type.jsonl')==lines(here/'finite-type.jsonl')[:6]
assert read(p/'raw-containment.json')==read(here/'raw-containment.json')
assert read(p/'guarded-roots.json')==read(here/'guarded-roots.json')
for x in here.glob('guard-*.json'):
 a,b=read(p/x.name),read(x);assert a==b,(x.name,a,b)
print('All exact cap, language inclusion, root binding and guard receipts matched.')
PY
sha256sum chart full.rows
