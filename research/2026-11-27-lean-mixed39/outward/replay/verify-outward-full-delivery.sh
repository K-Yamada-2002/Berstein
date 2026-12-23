#!/usr/bin/env bash
# Use already prepared pinned R7/W13 overlay and immutable #51 source data.
# The compiled exporter proposes entries; Lean independently checks every
# selected row and its successors against the immutable bitmap.
set -euo pipefail
unset PYTHONOPTIMIZE R7_UNGROUPED
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
[[ $# == 2 ]] || { echo 'Usage: verify-outward-full-delivery.sh DATA_DIR OUTPUT_DIR' >&2; exit 2; }
d=$(cd -- "$1" && pwd)
mkdir -p -- "$2"
out=$(cd -- "$2" && pwd)
[[ -z $(find "$out" -maxdepth 1 -name 'sweep-*' -print -quit) ]] || { echo 'OUTPUT_DIR contains old replay logs' >&2; exit 2; }
: "${R7_WORKDIR:?Set R7_WORKDIR to the prepared pinned R7/W13 replay workspace}"
: "${LEAN_PROJECT_ROOT:?Set LEAN_PROJECT_ROOT to the pinned upstream Lean directory}"
export R7_WORKDIR
R7_WORKDIR=$(cd -- "$R7_WORKDIR" && pwd)
src="$R7_WORKDIR/src"
project=$(cd -- "$LEAN_PROJECT_ROOT" && pwd)
[[ -z ${LEAN_BIN_DIR:-} ]] || export PATH="$LEAN_BIN_DIR:$PATH"
jobs=${OUTWARD_JOBS:-3}
export LEAN_NUM_THREADS=1
[[ "$jobs" =~ ^[1-8]$ ]] || { echo 'OUTWARD_JOBS must be 1 through 8' >&2; exit 2; }
(
 cd -- "$d"
 sha256sum -c <<'HASH'
24667bb9c4ed12f6d984a036af2ccf5f506972107147f059c1054b2f4fc63173  candidate.dat
182ea6b3075030e42d37b5b3a58ef9c944ee9ccb17406d7ceabe04be14f00018  candidate.json
81de7df8775a0d3237d37f63812ea8b5f520592538ab059ac253371d65b919f6  adopted.bin
45db6222373381950f9e19014844e2228c8dd2454f6c52a571e96dd5e6aacdb0  atlas.dat
HASH
)
cd -- "$project"
export LEAN_PATH="$src:$R7_WORKDIR/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
lean="$(lake env lean --print-prefix)/bin/lean"
scratch=$(mktemp -d)
pids=()
finish() {
  for pid in "${pids[@]}"; do kill "$pid" 2>/dev/null || :; done
  rm -rf -- "$scratch"
}
trap finish EXIT
for ((lane=0;lane<jobs;lane++)); do
 (
  mkdir -p "$scratch/$lane"
  for ((lo=lane*64;lo<6724;lo+=64*jobs)); do
    hi=$((lo+64))
    if ((hi>6724)); then hi=6724; fi
    pre="$out/sweep-$lo"
    "$R7_WORKDIR/export_graph" "$d/candidate.dat" "$d/adopted.bin" "$scratch/$lane" "$lo" "$hi" > "$pre.export" 2>&1
    "$lean" --run "$src/R7SparseReplay.lean" "$d/candidate.dat" "$d/adopted.bin" "$scratch/$lane" "$lo" "$hi" > "$pre.lean" 2>&1
    grep -F "accepted through $((hi-1)):" "$pre.lean" | grep -F 'grouped=true' > "$pre.pending"
    mv "$pre.pending" "$pre.pass"
    tail -1 "$pre.pass"
    rm -- "$scratch/$lane"/geometry_*.bin
  done
 ) &
 pids+=("$!")
done
status=0
for pid in "${pids[@]}"; do wait "$pid" || status=1; done
((status==0)) || exit 1
python3 "$here/summarize-outward-flex.py" "$out" "$d" --require-full |
  tee "$out/verification.json"
