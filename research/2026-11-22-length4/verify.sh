#!/usr/bin/env bash
# Run from a checkout where the pinned upstream submodule is initialized.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
old="$repo/upstream/Markov_interior/old"
cd -- "$repo"
python3 -B -S scripts/check_upstream.py
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
node "$here/prepare.cjs" "$work/geometry"
printf '%s  %s\n' e04ef560bc3146c423ab55188ce318bf8167b3840eda1526fe8a8c6dcfa0006c "$work/geometry.dat" | sha256sum -c -
python3 -B -S "$here/unpack.py" "$here/adopted.bits.xz.b64" "$work/adopted.bin"
python3 -B -S "$old/audit.py" "$work/geometry.dat" "$work/geometry.meta.json"
python3 -B -S "$here/audit_keys.py" "$work/geometry.meta.json"
node "$here/root.cjs" "$work/geometry.dat" "$work/geometry.meta.json" "$work/adopted.bin"
node "$here/noncentral.cjs"
python3 -B -S "$here/graft.py" "$work/geometry.meta.json" "$work/adopted.bin" "$here/graft-chain.json"
"${CXX:-c++}" -O3 -std=c++17 "$old/audit.cpp" -o "$work/independent_kernel"
pids=()
for begin in 0 225 450 675; do
  "$work/independent_kernel" "$work/geometry.dat" "$work/adopted.bin" "$begin" "$((begin+225))" >"$work/audit_$begin.log" 2>&1 &
  pids+=("$!")
done
status=0
for p in "${pids[@]}"; do wait "$p" || status=1; done
for begin in 0 225 450 675; do tail -n 2 "$work/audit_$begin.log"; done
exit "$status"
