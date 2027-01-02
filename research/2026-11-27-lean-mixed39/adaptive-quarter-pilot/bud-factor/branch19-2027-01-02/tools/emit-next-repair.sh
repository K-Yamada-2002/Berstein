#!/bin/bash
set -euo pipefail
base="$1";a="$2";b="$3"
: > "$base.ids"
for ((i=a;i<b;i+=5000)); do cat "r4safe/rank04-$i-$((i+5000)).repair.ids" >> "$base.ids"; done
sort -n -u -o "$base.ids" "$base.ids"
[ -s "$base.ids" ]
set +e
DIRECT_FLAGS=full-flags.txt DIRECT_PROTECTED=../stage28/work19/protected-bank.txt ./hybrid-long-4487 ../rank127/state/chart ../rank127/state/rows 64 8 "$base.ids" ../stage/data19/first19.txt 4 > "$base.trace" 2> "$base.emitter.log"
code=$?;echo "$code" > "$base.emitter.exit"
set -e
[ "$code" = 0 ] || [ "$code" = 2 ]
grep '^R ' "$base.trace" | cut -d' ' -f2 > "$base.success.ids"
