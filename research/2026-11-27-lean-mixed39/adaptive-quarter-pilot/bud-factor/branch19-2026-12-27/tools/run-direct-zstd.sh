#!/bin/bash
set -euo pipefail
b="$1";r="$2";parts="$3";file="$4";mode="${5:-selected-cached}"
fifo="$b.fifo";mkfifo "$fifo";trap 'rm -f "$fifo"' EXIT
p=../rank127/state
./direct-native "$p/rows" "$p/chart" ../restored/data19/first19.txt ../rank127/run/full-flags.txt "$fifo" "$b.ids" "$r" "$parts" "$mode" >"$b.direct-lean.log" 2>&1 &
pid=$!
set +e
if [[ "$file" == *.zst ]]; then zstd -dc "$file" >"$fifo"; else cat "$file" >"$fifo"; fi
a=$?
wait "$pid"; c=$?
set -e
printf '%s %s\n' "$a" "$c" >"$b.direct-exit"
[ "$a $c" = "0 0" ]
grep -F "direct rank $r $mode:" "$b.direct-lean.log"
sha256sum "$b.ids" "$file" "$b.direct-lean.log" > "$b.direct.sha256"
