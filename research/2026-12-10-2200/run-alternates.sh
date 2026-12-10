#!/bin/bash
set -eu
cd "$(dirname "$0")"
shopt -s nullglob
while read -r id bans root lo hi wid depth; do
  [[ "$depth" == 4 && "$id" != "f4198alt" ]] || continue
  for alt in "$id"/alt*/; do
    (
      cd "$alt"
      read -r lq hq < <(python3 -c 'import sys; from fractions import Fraction as F;print(*map(F,sys.argv[1:]))' "$lo" "$hi")
      node ../../audit-split-physical.mjs ../test.dat ../test.json ../seed.bin entry.json "$lq" "$hq" "$root" >audit.json
      PREFERENCE_LIVE=1 PREFERENCE_VERIFIED=1 SCOPE_REOPEN_FIRST=1 SCOPE_BATCH=32 SCOPE_THREADS=1 SCOPE_LAZY_INVERSE=1 SCOPE_CELL_INVERSE=1 ../../scope ../test.dat ../seed.bin demand.bin 6000 alt.bin regular >alt.log 2>alt.err
    ) &
    while (( $(jobs -pr | wc -l) >= 3 ));do wait -n || :;done
  done
done < chart-params.tsv
wait
