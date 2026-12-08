#!/bin/bash
set -euo pipefail
d=$(cd "$(dirname "$0")"&&pwd)
r="$d/receipts";out=$1
[[ ! -e "$out" ]];mkdir -p "$out"
node "$d/src/audit-binary-global-outer.mjs" "$r/binary-global-gap-target.json" > "$out/binary-outer.json"
cmp "$out/binary-outer.json" "$r/binary-global-gap-audit.json"
node "$d/src/audit-two-3-cylinder.mjs" "$r/binary-global-gap-target.json" "$r/binary-global-witness.jsonl" 16 > "$out/inside.json"
cmp "$out/inside.json" "$r/binary-global-witness-audit.json"
cat "$out/binary-outer.json" "$out/inside.json"
