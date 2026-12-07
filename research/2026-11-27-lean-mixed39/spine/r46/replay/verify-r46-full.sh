#!/usr/bin/env bash
# Use already prepared pinned R7/W13 overlay and immutable #44 source data.
# The compiled exporter proposes entries; Lean independently checks every
# selected row and its successors against the immutable bitmap.
set -euo pipefail
unset PYTHONOPTIMIZE R7_UNGROUPED
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
[[ $# == 2 ]] || { echo 'Usage: verify-r46-full.sh DATA_DIR OUTPUT_DIR' >&2; exit 2; }
d=$(cd -- "$1" && pwd)
mkdir -p -- "$2"
out=$(cd -- "$2" && pwd)

: "${R7_WORKDIR:?Set R7_WORKDIR to the prepared pinned R7/W13 replay workspace}"
: "${LEAN_PROJECT_ROOT:?Set LEAN_PROJECT_ROOT to the pinned upstream Lean directory}"
export R7_WORKDIR
R7_WORKDIR=$(cd -- "$R7_WORKDIR" && pwd)
src="$R7_WORKDIR/src"
project=$(cd -- "$LEAN_PROJECT_ROOT" && pwd)
[[ -z ${LEAN_BIN_DIR:-} ]] || export PATH="$LEAN_BIN_DIR:$PATH"
jobs=${R46_JOBS:-4}
[[ "$jobs" =~ ^[1-8]$ ]] || { echo 'R46_JOBS must be 1 through 8' >&2; exit 2; }
(
 cd -- "$d"
 sha256sum -c <<'HASH'
1a459cbde6d2024db89516701a149f84f1a98c68e85ccebe5c90f98e0b3b8562  candidate.dat
bcd646174f5b1a7018329fa7d9593838b1caa3fabb42686744790a918b656fc0  candidate.json
fa8261bc0b8f3a305010db584f4acea02e12716bbc811fd9fb264985a837a63f  adopted.bin
027f12f85f974bfd31dec52bb5421d2b29099290fe170cd1a2408617dace9462  atlas.dat
HASH
)
lo_bound=${R46_LO:-0}
hi_bound=${R46_HI:-3600}
[[ "$lo_bound" =~ ^[0-9]+$ && "$hi_bound" =~ ^[0-9]+$ ]] || exit 2
(( lo_bound%16==0 && hi_bound%16==0 && lo_bound<hi_bound && hi_bound<=3600 )) || exit 2
# Validate every existing receipt before restarting with the same pins.
python3 "$here/summarize-r46.py" "$out" "$d" > /dev/null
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
  for ((lo=lo_bound+lane*16;lo<hi_bound;lo+=16*jobs)); do
    hi=$((lo+16))
    if ((hi>3600)); then hi=3600; fi
    pre="$out/sweep-$lo"
    [[ ! -s "$pre.pass" ]] || continue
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
flag=()
if [[ ${R46_REQUIRE_FULL:-0} == 1 ]]; then flag=(--require-full); fi
python3 "$here/summarize-r46.py" "$out" "$d" "${flag[@]}" |
  tee "$out/verification.json"
