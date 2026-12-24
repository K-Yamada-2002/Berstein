#!/usr/bin/env bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
R=$(realpath "$1")
W=$(realpath -m "$2")
mkdir -p "$W"; cd "$W"
cp "$D"/{switch_graph.py,finite_type.py,sft_envelope.py,independent.py,audit_containment.py,low-cap.json,safe-envelope-11-sym.json} .
export BERSTEIN_RESEARCH="$R/research"
python3 -B switch_graph.py > scan.jsonl
cmp scan.jsonl "$D/scan.jsonl"
python3 -B - <<'PY' > containment.json
import json
from switch_graph import build,L
from finite_type import suffix_graph,compare,strict_union
G,_=build(2);A=suffix_graph(L[0]);B=suffix_graph(L[1])
print(json.dumps(dict(A_in_switch=compare(A,G),B_in_switch=compare(B,G),strict_union=strict_union(G,A,B)),indent=2))
PY
cmp containment.json "$D/containment.json"
python3 -B sft_envelope.py > envelopes.jsonl
cmp envelopes.jsonl "$D/envelopes.jsonl"
cmp safe-envelope-11-sym.json "$D/safe-envelope-11-sym.json"
python3 -B independent.py --switch-only > independent.jsonl
cmp independent.jsonl "$D/independent.jsonl"
python3 -B independent.py --envelope-only > envelope-audit.jsonl
cmp envelope-audit.jsonl "$D/envelope-audit.jsonl"
python3 -B audit_containment.py > raw-containment.json
cmp raw-containment.json "$D/raw-containment.json"
B=$(python3 -B -c 'import json;print(",".join(json.load(open("safe-envelope-11-sym.json"))["bans"]))')
python3 -B -S "$R/research/2026-12-04-finite-guard/finite-guard.py" 4268763/1000000 24 1132233/1222213 "$B" > guard-alt-python.json
node "$R/research/2026-12-04-finite-guard/check-directed.mjs" 4268763/1000000 24 1132233/1222213 "$B" > guard-alt-node.json
cmp guard-alt-python.json "$D/guard-alt-python.json"
cmp guard-alt-node.json "$D/guard-alt-node.json"
python3 -B "$D/root_binding.py" "$R" safe-envelope-11-sym.json > root-binding.json
cmp root-binding.json "$D/root-binding.json"
sha256sum -c "$D/candidate-chart.sha256"
echo "Exact sharp cap, raw finite-language inclusion, and alternative root guard verified; no closed interval."
