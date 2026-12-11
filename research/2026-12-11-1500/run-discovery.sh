#!/bin/bash
set -euo pipefail
S=$(cd -- "$(dirname -- "$0")"&&pwd)
mkdir -p "${1:?output directory}"; cd "$1"
mkdir -p raw base18
cp "$S/receipts/marked-input.json" base18/
for t in 4.3734732 4.373473 4.37347 4.37346 4.37345 4.3734 4.37325;do
 for i in 10 13 18;do python3 "$S/src/guard_frontier.py" "$t" "$i" >"raw/$t-$i.json";done
 python3 "$S/src/state_frontier.py" "$t" 13 >"$t.context.json"
 python3 "$S/src/context_words.py" "$t.context.json" >"$t.uniform.json"
done
for pair in '4.3734732 10' '4.3734732 13' '4.373473 10' '4.373473 13' '4.37347 10' '4.37347 13' '4.37346 13' '4.37345 13' '4.3734 13' '4.37325 13'; do
 read -r t n <<< "$pair"
 python3 "$S/src/choose.py" "$t" "$n" >"shortlist-$t-$n.json"
done
python3 "$S/src/shortlist-factors.py" >factor-sweep.json
