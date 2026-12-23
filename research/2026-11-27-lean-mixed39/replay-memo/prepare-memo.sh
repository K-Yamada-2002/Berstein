#!/usr/bin/env bash
# Usage: prepare-memo.sh BUILD_DIR
# Prepare both optional replay accelerations, without editing upstream.
set -euo pipefail
unset PYTHONOPTIMIZE R7_UNGROUPED
here=$(cd -- "$(dirname -- "$0")" && pwd)
[[ $# == 1 ]] || { echo 'usage: prepare-memo.sh BUILD_DIR' >&2; exit 2; }
: "${R7_WORKDIR:?Prepare the pinned #40 overlay first}"
: "${LEAN_PROJECT_ROOT:?Set to the pinned upstream Lean project}"
root=$(cd -- "$LEAN_PROJECT_ROOT" && pwd)
r7=$(cd -- "$R7_WORKDIR" && pwd)
mkdir -p -- "$1"
m=$(cd -- "$1" && pwd)
[[ -z ${LEAN_BIN_DIR:-} ]] || export PATH="$LEAN_BIN_DIR:$PATH"
cd -- "$root"
lean="$(lake env lean --print-prefix)/bin/lean"
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
export LEAN_PATH="$m:$r7/src:$r7/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
cp "$here"/Memo{Replay,ReplayMain,Bench,Stream}.lean "$m/"
cd -- "$m"
"$lean" -DautoImplicit=false -o MemoReplay.olean MemoReplay.lean
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp "$root/scripts/export_graph.cpp" "$t/"
(
  cd -- "$t"
  echo '8829d56c1272eb032cc5f82c5c4f4cfa2c13ea5b1f94607bdc0149d0defb98e4  export_graph.cpp' | sha256sum -c -
  patch -s < "$here/lazy-error-strings.patch"
  mkdir export-perf
  mv export_graph.cpp export-perf/export_graph_view.cpp
  python3 -B "$here/emit-prefilter.py"
  echo '6d20962fb823cd9ba225e66fcd965eb7bc902c3a0328aa4dd9d96cdb92078fbf  export-perf/export_graph_prefilter.cpp' | sha256sum -c -
  "${CXX:-c++}" -std=c++17 -O3 export-perf/export_graph_prefilter.cpp -o "$m/export_graph_prefilter"
  cp "$here/emit-two-sided.py" export-perf/
  python3 -B export-perf/emit-two-sided.py
  echo "a855d85c7d224691bd45c991786d70d01124e299cc7edf8cef06c1aaf660dcb0  export-perf/export_graph_two_sided.cpp" | sha256sum -c -
  "${CXX:-c++}" -std=c++17 -O3 export-perf/export_graph_two_sided.cpp -o "$m/export_graph_two_sided"
  cp "$here/emit-packed-bins.py" export-perf/
  python3 -B export-perf/emit-packed-bins.py
  echo "0bd05bd5ab8033fb5c8bd6a250a1821ba7db54e48e8af15f9ac22b1e07386721  export-perf/export_graph_packed_bins.cpp" | sha256sum -c -
  "${CXX:-c++}" -std=c++17 -O3 export-perf/export_graph_packed_bins.cpp -o "$m/export_graph_packed_bins"
)
