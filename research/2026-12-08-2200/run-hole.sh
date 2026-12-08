#!/bin/bash
set -euo pipefail
unset PYTHONOPTIMIZE
d=$(cd "$(dirname "$0")"&&pwd)
r="$d/receipts"; old="$d/../2026-12-08-1500"; out=$1
[[ ! -e "$out" ]];mkdir -p "$out"
node "$d/src/audit-binary-local-outer.mjs" "$r/binary-local-outer-target.json" > "$out/outer.json"
cmp "$out/outer.json" "$r/binary-local-outer-audit.json"
python3 - "$r/inside-binary-hole.jsonl" "$out" <<'PY' >"$out/tasks"
import sys,json
from pathlib import Path
D=Path(sys.argv[2])
for x in map(json.loads,open(sys.argv[1])):
 if not x['found']:continue
 rank=x['rank']
 (D/f'{rank}.results.jsonl').write_text(json.dumps(x)+'\n')
 print(rank,','.join(x['bans']),'/'.join(x['root']))
PY
while read -r rank bans root;do
 python3 "$old/marked-exact-envelope.py" "$bans" "$root" 120 > "$out/$rank.proposed.json"
 node "$old/audit-marked-general.mjs" "$out/$rank.proposed.json" > "$out/$rank.audit.json"
done < "$out/tasks"
node "$d/src/audit-marked-binary-insert.mjs" "$out/"*.results.jsonl > "$out/alternatives.jsonl"
cmp "$out/alternatives.jsonl" "$r/inside-binary-hole-audit.jsonl"
cat "$out/outer.json"
printf '%s\n' "14 independently verified subsets in other entrances; exact hole for the original one."
