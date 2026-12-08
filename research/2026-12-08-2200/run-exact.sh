#!/bin/bash
set -euo pipefail
unset PYTHONOPTIMIZE
d=$(cd "$(dirname "$0")"&&pwd)
old="$d/../2026-12-08-1500"; g="$old/receipts/short-410-guards.json"
r="$d/receipts"; out=$1
[[ ! -e "$out" ]];mkdir -p "$out"/{guards,frontier}
node "$d/src/audit-hall-upper.mjs" "$r/hall-upper.jsonl" > "$out/hall-upper.jsonl"
cmp "$out/hall-upper.jsonl" "$r/hall-upper-audit.jsonl"
node "$d/src/audit-short-dimension.mjs" "$r/short-dimension-lower.jsonl" > "$out/dim-lower.jsonl"
cmp "$out/dim-lower.jsonl" "$r/short-dimension-lower-audit.jsonl"
python3 - "$g" <<'PY' > "$out/guards/tasks"
import json,sys
for x in json.load(open(sys.argv[1]))['guards']:
 print(x['rank'],','.join(x['bans']),'/'.join(x['root']))
PY
while read -r rank bans root;do
 python3 "$old/marked-exact-envelope.py" "$bans" "$root" 120 > "$out/guards/$rank.proposed.json"
 node "$old/audit-marked-general.mjs" "$out/guards/$rank.proposed.json" > "$out/guards/$rank.verified.json"
done < "$out/guards/tasks"
node "$d/src/audit-dimension-window.mjs" "$r/short-dimension-lower.jsonl" "$r/short-full-dimension-window.jsonl" "$out/guards" 4.099995 4.100005 > "$out/large.jsonl"
cmp "$out/large.jsonl" "$r/full-dimension-window-audit.jsonl"
node "$d/src/audit-dimension-window.mjs" "$r/short-dimension-lower.jsonl" "$r/short-tiny-window.jsonl" "$out/guards" 4.099999999 4.100000001 > "$out/small.jsonl"
cmp "$out/small.jsonl" "$r/tiny-dimension-window-audit.jsonl"
node "$d/src/short-window-exclusion.mjs" "$g" > "$out/omit.json"
cmp "$out/omit.json" "$r/short-window-exclusion.json"
for b in 1213111312 1311131212 3121212131; do
 read -r bans root < <(python3 - "$r/$b.results.jsonl" <<'PY'
import sys,json
a=json.loads(open(sys.argv[1]).readline());print(','.join(a['bans']),'/'.join(a['root']))
PY
 )
 python3 "$old/marked-exact-envelope.py" "$bans" "$root" 120 > "$out/frontier/$b.proposed.json"
 node "$old/audit-marked-general.mjs" "$out/frontier/$b.proposed.json" > "$out/frontier/$b.audit.json"
 cp "$r/$b.results.jsonl" "$out/frontier/"
done
node "$d/src/audit-marked-binary-insert.mjs" "$out/frontier/"*.results.jsonl > "$out/sealed.jsonl"
cmp "$out/sealed.jsonl" "$r/sealed-frontier-audit.jsonl"
echo "23 thickness and dimension witnesses; 22 + 6 short-root windows; six sealed frontier windows verified."
