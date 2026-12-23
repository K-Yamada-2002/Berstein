#!/usr/bin/env bash
# A checkpointed replay of one of the two still-open bridge tables.
set -euo pipefail
unset R7_UNGROUPED PYTHONOPTIMIZE
export LC_ALL=C LEAN_NUM_THREADS=1
[[ $# -ge 3 && $# -le 5 ]] || { echo 'usage: verify-bridge-full.sh r46|r43 DATA_DIR OUTPUT_DIR [JOBS] [MAX_SHARDS]' >&2; exit 2; }
[[ $1 == r46 || $1 == r43 ]] || exit 2
case_id=$1
here=$(cd -- "$(dirname -- "$0")" && pwd)
: "${R7_WORKDIR:?Set to the prepared #40 workspace}"
: "${LEAN_PROJECT_ROOT:?Set to the pinned upstream Lean checkout}"
: "${MEMO_BUILD_DIR:?Run replay-memo/prepare-memo.sh first}"
data=$(realpath "$2"); mkdir -p "$3"; out=$(realpath "$3")
m=$(realpath "$MEMO_BUILD_DIR"); p=$(realpath "$LEAN_PROJECT_ROOT"); r=$(realpath "$R7_WORKDIR")
jobs=${4:-4}; limit=${5:-10000}
[[ "$jobs" =~ ^[1-8]$ && "$limit" =~ ^[1-9][0-9]*$ ]] || exit 2
( cd "$data"; sha256sum -c "$here/$case_id/graph-sha256.txt" )
[[ -z ${LEAN_BIN_DIR:-} ]] || export PATH="$LEAN_BIN_DIR:$PATH"
cd "$p"
lean="$(lake env lean --print-prefix)/bin/lean"
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
export LEAN_PATH="$m:$r/src:$r/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
exporter="$m/export_graph_two_sided"
if [[ -x "$m/export_graph_packed_bins" ]]; then exporter="$m/export_graph_packed_bins"; fi
exec python3 "$here/../replay-memo/replay-stream.py" "$data" "$out" "$jobs" "$limit" "$lean" "$m/MemoStream.lean" "$exporter" "$here/$case_id/replay/summarize-warm.py" warm
