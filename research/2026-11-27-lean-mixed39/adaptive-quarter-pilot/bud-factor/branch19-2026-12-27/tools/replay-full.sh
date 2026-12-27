#!/bin/bash
set -euo pipefail
r="$1"; cap=$((r+3)); [ "$cap" -le 8 ] || cap=8
n=$(printf '%02d' "$r")
p=../rank127/state
fifo="rank$n.fifo"
mkfifo "$fifo"
trap 'rm -f "$fifo"' EXIT
# Stream untrusted proofs to a compressed archive and the pinned native Lean checker.
# Mark success only if all three processes succeed and the complete exact ID set is checked.
(../restored/native19/first-at-native "$p/rows" "$p/chart" ../restored/data19/first19.txt "$fifo" "rank$n.ids" "$r" full-cached > "rank$n.lean.log" 2>&1) &
pid=$!
set +e
./emitter "$p/chart" "$p/rows" 16 "$cap" "rank$n.ids" ../restored/data19/first19.txt "$r" 2>"rank$n.emitter.log" | tee "$fifo" | zstd -3 -T1 -q -o "rank$n.trace.zst.tmp"
codes=("${PIPESTATUS[@]}")
wait "$pid"; lc=$?
set -e
printf '%s\n' "${codes[*]} $lc" > "rank$n.exit"
[ "${codes[*]} $lc" = "0 0 0 0" ] || exit 1
grep -F "rank $r full-cached:" "rank$n.lean.log"
mv "rank$n.trace.zst.tmp" "rank$n.trace.zst"
sha256sum "rank$n.ids" "rank$n.trace.zst" "rank$n.lean.log" "rank$n.emitter.log" > "rank$n.SHA256SUMS"
