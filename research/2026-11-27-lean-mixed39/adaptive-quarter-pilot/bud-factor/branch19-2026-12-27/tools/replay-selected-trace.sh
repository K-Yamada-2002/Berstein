#!/bin/bash
set -euo pipefail
base="$1"; r="$2"; p=../rank127/state
fifo="$base.replay.fifo"
mkfifo "$fifo";trap 'rm -f "$fifo"' EXIT
../restored/native19/first-at-native "$p/rows" "$p/chart" ../restored/data19/first19.txt "$fifo" "$base.ids" "$r" selected-cached >"$base.selected.log" 2>&1 &
pid=$!
set +e
zstd -dc "$base.trace.zst" >"$fifo"
a=$?
wait "$pid"; b=$?
set -e
printf '%s %s\n' "$a" "$b" >"$base.selected.exit"
[ "$a $b" = "0 0" ]
grep -F "rank $r selected-cached:" "$base.selected.log"
sha256sum "$base.ids" "$base.trace.zst" "$base.selected.log" >"$base.selected.sha256"
