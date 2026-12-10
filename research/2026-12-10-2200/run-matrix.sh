#!/usr/bin/env bash
set -euo pipefail
BUDGET=${1:-12000000}
tags=("${@:2}")
for id in "${tags[@]}"; do
  read -r _ lo hi bins < <(grep "^$id " regions.tsv)
  (
   set -e
   for m in raw filt cond; do
    (time ./cmsh "$lo" "$hi" "$bins" "$BUDGET" 36 6 "$m" width >"${id}-${m}-${BUDGET}.json") 2>"${id}-${m}-${BUDGET}.time"
   done
  ) &
done
status=0
for p in $(jobs -p); do wait "$p" || status=1; done
exit "$status"
