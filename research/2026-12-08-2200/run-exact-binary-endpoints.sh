#!/bin/bash
set -euo pipefail
d=$(cd "$(dirname "$0")"&&pwd);r="$d/receipts";out=$1
[[ ! -e "$out" ]];mkdir -p "$out"
for pair in 'binary-local-outer-target.json binary-local-outer-target' 'alternate-restricted-target.json alternate.widest.target' 'binary-global-gap-target.json binary-global-gap-target'; do
 read -r input output <<<"$pair"
 node "$d/src/audit-exact-binary-gap.mjs" "$r/$input" > "$out/$output.json"
 cmp "$out/$output.json" "$r/exact-$output.json"
 cat "$out/$output.json"
done
