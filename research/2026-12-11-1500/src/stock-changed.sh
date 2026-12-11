#!/bin/bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd); name=$1; children=$2; parents=$3; label=$4; J=$5
cd "$D/charts/$name"; n=$(awk 'NR==1{print $2*$2}' candidate.dat)
pids=()
date -u +%FT%TZ >"$label.start.utc"
for ((i=0;i<J;i++));do
  (TIMEFORMAT='real %R user %U sys %S'; {
     time "$D/stock-reclose" candidate.dat "$children" "$((i*n/J))" "$(((i+1)*n/J))" "$parents" > "$label.$i.jsonl" 2> "$label.$i.err";
   } 2>"$label.$i.time") &
  pids+=("$!")
done
for p in "${pids[@]}";do wait "$p" || :;done
python3 "$D/stock-receipt.py" "$label" "$J" "$n" "$parents" >"$label.receipt.json"
date -u +%FT%TZ >"$label.end.utc"
