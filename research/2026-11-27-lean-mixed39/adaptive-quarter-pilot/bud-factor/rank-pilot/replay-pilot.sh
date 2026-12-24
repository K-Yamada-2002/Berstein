#!/bin/bash
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
SRC=$(realpath "$HERE/..")
BUILD=$(realpath "$1")
NUMERIC=$(realpath "$2")
RANK=$(realpath "$3")
LEAN=$(realpath "$4")
OUT=$(realpath -m "$5")
mkdir "$OUT" "$OUT/proofs"
# LEAN_PATH supplied as in replay-hazel.sh. Use a separate proof
# directory; never change the fixed bulk replay's build.
export LEAN_PATH="$OUT/proofs:$BUILD:$LEAN_PATH"
for f in HazelPeriodPilot HazelDonorWitness HazelRankPilot HazelRankSound HazelRankReplayPilot HazelRankPath HazelRankMono; do
 cp "$SRC/$f.lean" "$OUT/proofs/"
 (cd "$OUT/proofs"; "$LEAN" -o "$f.olean" "$f.lean") > "$OUT/$f.log" 2>&1
 ! grep -q 'sorryAx\|error:' "$OUT/$f.log"
done
printf '%s  %s\n' 7e181a813af44905cbc411f30474d26f38e5e8166bd5bd9695187b4dd72d7084 "$RANK/earned1.rows" | sha256sum -c -
python3 -B "$SRC/emit-hazel-trace.py" "$NUMERIC/research/2026-12-20-width/verify.cpp" --runtime-ids original-zero > "$OUT/original-zero.cpp"
python3 "$HERE/make-pilot-emitter.py" "$OUT/original-zero.cpp" > "$OUT/selected-rank.cpp"
"${CXX:-c++}" -O3 -std=c++17 "$OUT/selected-rank.cpp" -o "$OUT/selected-rank"
"$OUT/selected-rank" "$BUILD/hazel-chart" "$BUILD/hazel-rows" 16 5 "$HERE/pilot2-one.ids" "$RANK/earned1.rows" 2 > "$OUT/pilot2-one.trace" 2> "$OUT/pilot2-emitter.log"
# The row was first selected from a 40-row pilot; selected-alone
# regeneration yields the same deterministic trace for this row.
cmp "$HERE/pilot2-one.trace" "$OUT/pilot2-one.trace"
"$LEAN" --run "$OUT/proofs/HazelRankReplayPilot.lean" "$BUILD/hazel-rows" "$BUILD/hazel-chart" "$RANK/earned1.rows" "$OUT/pilot2-one.trace" "$HERE/pilot2-one.ids" 2 "$OUT/pilot1-deps.ids" > "$OUT/pilot2-lean.log"
cmp "$HERE/pilot1-deps.ids" "$OUT/pilot1-deps.ids"
diff "$HERE/pilot2-one-lean.log" "$OUT/pilot2-lean.log"
"$OUT/selected-rank" "$BUILD/hazel-chart" "$BUILD/hazel-rows" 16 4 "$OUT/pilot1-deps.ids" "$RANK/earned1.rows" 1 > "$OUT/pilot1-deps.trace" 2> "$OUT/pilot1-emitter.log"
xz -dc "$HERE/pilot1-deps.trace.xz" | cmp - "$OUT/pilot1-deps.trace"
"$LEAN" --run "$OUT/proofs/HazelRankReplayPilot.lean" "$BUILD/hazel-rows" "$BUILD/hazel-chart" "$RANK/earned1.rows" "$OUT/pilot1-deps.trace" "$OUT/pilot1-deps.ids" 1 "$OUT/pilot0-deps.ids" > "$OUT/pilot1-lean.log"
test ! -s "$OUT/pilot0-deps.ids"
diff "$HERE/pilot1-deps-lean.log" "$OUT/pilot1-lean.log"
python3 - "$OUT/empty-rank.rows" <<'PY'
from pathlib import Path
import sys
Path(sys.argv[1]).write_bytes(b'\n'*1478232)
PY
if "$LEAN" --run "$OUT/proofs/HazelRankReplayPilot.lean" "$BUILD/hazel-rows" "$BUILD/hazel-chart" "$OUT/empty-rank.rows" "$OUT/pilot2-one.trace" "$HERE/pilot2-one.ids" 2 "$OUT/empty-deps.ids" > "$OUT/negative-empty-mask.log" 2>&1;then
 echo 'unexpected acceptance of empty rank mask';exit 1
fi
grep 'rank row 14246: checker rejected' "$OUT/negative-empty-mask.log"
