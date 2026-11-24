#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
mode=${1:-}
case "$mode" in ''|--quick) ;; *) echo "usage: $0 [--quick]" >&2; exit 2;; esac
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "${BERSTEIN_REPLAY_REPO:-$here/../..}" && pwd)
python3 -I -B -S "$repo/scripts/check_upstream.py"
old="$repo/upstream/Markov_interior/old"
(cd "$here" && sha256sum -c scripts.sha256)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
node "$here/generate.cjs" "$work/geometry" 4
python3 -I -B -S "$here/unpack.py" "$here/adopted.bits.xz.b64" "$work/adopted.bin"
(cd "$work" && sha256sum -c "$here/prepared-inputs.sha256")
args=("$work/geometry.dat" "$work/geometry.meta.json" "$work/adopted.bin")
python3 -I -B -S "$here/audit.py" "${args[@]:0:2}"
python3 -I -B -S "$here/direct_union_short.py" "${args[@]}" | tee "$work/root.json"
python3 -I -B -S "$here/verify-lower-1546.py" "${args[@]}" "$here/chain-lower.json"
python3 -I -B -S "$here/verify-sqrt20-1646.py" "${args[@]}" "$here/chain-sqrt.json"
python3 -I -B -S "$here/audit_fixed_core_313.py" "$here/chain-lower.json" "$here/chain-sqrt.json"
node "$here/exact-sqrt20-floor.cjs"
python3 -I -B -S "$here/audit_report.py" "$work/root.json" "$here/chain-lower.json" "$here/chain-sqrt.json" "$work/adopted.bin"
if [[ "$mode" = --quick ]]; then
  echo 'Quick replay passed; full C++ closure is not checked in this run.'
  exit 0
fi
"${CXX:-c++}" -O3 -std=c++17 "$old/audit.cpp" -o "$work/independent_kernel"
pids=()
for begin in 0 81 162 243; do
  "$work/independent_kernel" "$work/geometry.dat" "$work/adopted.bin" "$begin" "$((begin+81))" >"$work/audit-$begin.jsonl" 2>&1 &
  pids+=("$!")
done
status=0
for p in "${pids[@]}"; do wait "$p" || status=1; done
for begin in 0 81 162 243; do tail -n2 "$work/audit-$begin.jsonl"; done
[[ "$status" = 0 ]]
python3 -I -B -S "$here/audit_report.py" "$work/root.json" "$here/chain-lower.json" "$here/chain-sqrt.json" "$work/adopted.bin" "$work"/audit-*.jsonl
