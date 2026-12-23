#!/usr/bin/env bash
# Usage: verify-length4-full.sh DATA_DIR OUTPUT_DIR [JOBS] [MAX_SHARDS]
# Retain OUTPUT_DIR to resume. Require exactly full coverage before
# reporting a complete replay. The exporter is untrusted.
set -euo pipefail
unset R7_UNGROUPED PYTHONOPTIMIZE
export LC_ALL=C LEAN_NUM_THREADS=1
here=$(cd -- "$(dirname -- "$0")" && pwd)
[[ $# -ge 2 && $# -le 4 ]] || exit 2
P=$(cd -- "$1" && pwd)
mkdir -p -- "$2/logs"
S=$(cd -- "$2" && pwd)
A="$P/adopted.bin"
jobs=${3:-3}
lim=${4:-10000}
[[ "$jobs" =~ ^[1-8]$ && "$lim" =~ ^[1-9][0-9]*$ ]] || exit 2
: "${R7_WORKDIR:?Set R7_WORKDIR to the prepared #40 workspace}"
: "${LEAN_PROJECT_ROOT:?Set LEAN_PROJECT_ROOT to the pinned upstream Lean project}"
R7=$(cd -- "$R7_WORKDIR" && pwd)
PROJECT=$(cd -- "$LEAN_PROJECT_ROOT" && pwd)
[[ -z ${LEAN_BIN_DIR:-} ]] || export PATH="$LEAN_BIN_DIR:$PATH"
( cd "$P"; sha256sum -c "$here/../length4-sha256.txt" )
cd "$PROJECT"
lean="$(lake env lean --print-prefix)/bin/lean"
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
export LEAN_PATH="$R7/src:$R7/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
runner="$R7/src/R7SparseReplay.lean"
exporter="$R7/export_graph"
if [[ -n ${MEMO_BUILD_DIR:-} ]]; then
  m=$(cd -- "$MEMO_BUILD_DIR" && pwd)
  test -f "$m/MemoReplay.olean"
  test -x "$m/export_graph_prefilter"
  export LEAN_PATH="$m:$LEAN_PATH"
  runner="$m/MemoReplayMain.lean"
  exporter="$m/export_graph_prefilter"
fi
if [[ -n ${MEMO_BUILD_DIR:-} && -x "$m/export_graph_two_sided" ]]; then
  exec python3 "$here/../../replay-memo/replay-stream.py" "$P" "$S" "$jobs" "$lim" "$lean" "$m/MemoStream.lean" "$m/export_graph_two_sided" "$here/summarize.py" warm
fi
bounds=$(mktemp)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"; rm -f "$bounds"' EXIT
python3 "$here/summarize.py" "$S/logs" "$A" --queue "$lim" > "$bounds"
run_shard() {
  local lo=$1 hi=$2 t p
  t=$(mktemp -d "$tmp/shard.XXXX")
  p="$S/logs/range-$lo-$hi"
  "$exporter" "$P/candidate.dat" "$A" "$t" "$lo" "$hi" > "$p.export" 2>&1
  "$lean" --run "$runner" "$P/candidate.dat" "$A" "$t" "$lo" "$hi" > "$p.lean" 2>&1
  tail -n 1 "$p.lean" | grep -F "accepted through $((hi-1)):" | grep -F 'grouped=true' > "$p.pending"
  mv "$p.pending" "$p.pass"
  cat "$p.pass"
  rm -rf -- "$t"
}
export P S A R7 lean tmp runner exporter
export -f run_shard
xargs -r -n2 -P "$jobs" bash -euo pipefail -c 'run_shard "$1" "$2"' _ < "$bounds"
python3 "$here/summarize.py" "$S/logs" "$A" > "$S/verification.new"
mv "$S/verification.new" "$S/verification.json"
cat "$S/verification.json"
