#!/usr/bin/env bash
# Run from the existing lean-r7 directory. Pins are inherited from the
# R7/semantic setup; the C++ code only proposes witnesses to Lean.
set -euo pipefail
unset PYTHONOPTIMIZE R7_UNGROUPED
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
project=$(cd -- "${LEAN_PROJECT_ROOT:-"$repo/upstream/Lean"}" && pwd)
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
jobs=${W13_JOBS:-4}
[[ "$jobs" =~ ^[1-8]$ ]] || { echo 'W13_JOBS must be 1…8' >&2; exit 2; }
cleanup=
if [[ -z ${R7_WORKDIR:-} ]]; then
  export R7_WORKDIR
  R7_WORKDIR=$(mktemp -d)
  cleanup="$R7_WORKDIR"
else
  mkdir -p "$R7_WORKDIR"
  export R7_WORKDIR
  R7_WORKDIR=$(cd -- "$R7_WORKDIR" && pwd)
fi
scratch=
pids=()
finish() {
  for pid in "${pids[@]}"; do kill "$pid" 2>/dev/null || :; done
  if [[ -n "$scratch" ]]; then rm -rf -- "$scratch"; fi
  if [[ -n "$cleanup" ]]; then rm -rf -- "$cleanup"; fi
}
trap finish EXIT
bash "$here/verify-r7-lean.sh"
bash "$here/verify-w13-semantic.sh"
d="$R7_WORKDIR/w13-data"
src="$R7_WORKDIR/src"
out="$R7_WORKDIR/w13-full-$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -- "$out"
scratch=$(mktemp -d)
(
 cd -- "$d"
 sha256sum -c <<'HASH'
1167c35b12823060c4d7a7e9612911ec5a8f25ed372f113c13226bc3d5a9c709  candidate.dat
6c36231f7f01e474cd3e3d5e3af2b0416ce18b7b97365d8c1fbcd76a3e1edcf9  adopted.bin
HASH
)
cd -- "$project"
export LEAN_PATH="$src:$R7_WORKDIR/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
lean="$(lake env lean --print-prefix)/bin/lean"
for ((lane=0;lane<jobs;lane++)); do
 (
  mkdir -p "$scratch/$lane"
  for ((lo=lane*64;lo<6400;lo+=64*jobs)); do
    hi=$((lo+64))
    pre="$out/sweep-$lo"
    "$R7_WORKDIR/export_graph" "$d/candidate.dat" "$d/adopted.bin" "$scratch/$lane" "$lo" "$hi" > "$pre.export" 2>&1
    "$lean" --run "$src/R7SparseReplay.lean" "$d/candidate.dat" "$d/adopted.bin" "$scratch/$lane" "$lo" "$hi" > "$pre.lean" 2>&1
    grep -F "accepted through $((hi-1)):" "$pre.lean" | grep -F 'grouped=true' > "$pre.pass"
    tail -1 "$pre.pass"
    rm -- "$scratch/$lane"/geometry_*.bin
  done
 ) &
 pids+=("$!")
done
status=0
for pid in "${pids[@]}"; do wait "$pid" || status=1; done
((status==0)) || exit 1
python3 "$here/fixture/summarize-w13.py" "$out" "$d" --require-full |
  tee "$out/verification.json"
