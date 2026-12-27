#!/bin/bash
set -euo pipefail
r="$1"; start="$2"; stride="$3"; stop="$4"
n=$(printf '%02d' "$r"); total=$(wc -l < "rank$n.ids")
[ "$stop" -le "$total" ]||stop=$total
while [ "$start" -lt "$stop" ]; do
 end=$((start+stride)); [ "$end" -le "$stop" ]||end=$stop
 echo "BEGIN $r $start $end $(date -Iseconds)" >>"rank$n.batches.log"
 ./replay-batch.sh "$r" "$start" "$end"
 echo "DONE $r $start $end $(date -Iseconds)" >>"rank$n.batches.log"
 start=$end
done
