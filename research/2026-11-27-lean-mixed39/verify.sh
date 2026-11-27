#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
python3 -B "$repo/scripts/check_upstream.py"
leanproject=${LEAN_PROJECT_ROOT:-"$repo/upstream/Lean"}
leanproject=$(cd "$leanproject" && pwd)
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
# The override permits replay with a prepared copy of the same pinned Lean project.
(cd "$leanproject"; echo 'fb6ac281adb6a48329783d7ef5b0f204e7b2b7b7505aa605df7ffd6f2a8de8cb  Berstein/FiniteCover.lean' | sha256sum -c -)
python3 - "$leanproject/lake-manifest.json" <<'PIN_MATHLIB'
import json,sys
m=json.load(open(sys.argv[1]))
assert any(p['name']=='mathlib' and p['rev']=='520045ab14e26149ee970e2e617ca04b09bde5d6' for p in m['packages'])
PIN_MATHLIB
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
cp "$repo/research/2026-11-27-mixed-floor/grouped-roots.json" .
cp "$here"/{gen_chain.py,gen_graft.py,gen_cell4.py,Graft.template} .
src="$repo/research/2026-11-26-atomic-floor"
sed "s/('1221','1332')]/('1221','1332'),('12','12'),('11','132'),('11','133')]/" "$src/generate.py" > gen_root.py
python3 -B gen_root.py base 1313,3131,21312 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10
python3 -B "$src/bands-atomic.py" base atomic
python3 -B "$src/add-balanced.py" atomic candidate 3/2
python3 -B gen_chain.py
python3 -B gen_graft.py
cmp Mixed39Chain.lean "$here/Mixed39Chain.lean"
cmp Mixed39Graft.lean "$here/Mixed39Graft.lean"
cd "$leanproject"
lake env lean --version | grep -F 'version 4.32.1' | grep -F 'f054605aea4b840552cca2e725580bffd1e1b704'
lake env lean -o "$tmp/Mixed39Chain.olean" --root="$tmp" "$tmp/Mixed39Chain.lean"
export LEAN_PATH="$tmp${LEAN_PATH:+:$LEAN_PATH}"
lake env lean --root="$tmp" "$tmp/Mixed39Graft.lean"

if [[ ${1:-} = --cell4 || ${1:-} = --successor-cell ]]; then
  cd "$tmp"
  python3 -B "$src/pack.py" unpack "$repo/research/2026-11-27-mixed-floor/adopted.bits.xz.b64" frozen.bin 0f86154d2aa6a1986dc32e637b53506e845aac1bcba2aecdafe90aefacd33d93
  e="$repo/upstream/Lean/scripts/export_graph.cpp"
  echo "8829d56c1272eb032cc5f82c5c4f4cfa2c13ea5b1f94607bdc0149d0defb98e4  $e" | sha256sum -c -
  "${CXX:-c++}" -std=c++17 -O3 "$e" -o export_graph
  ./export_graph candidate.dat frozen.bin "$tmp" 0 1
  python3 -B gen_cell4.py candidate.dat frozen.bin geometry_0.bin
  cmp Mixed39Cell4.lean "$here/Mixed39Cell4.lean"
  cd "$leanproject"
  lake env lean --root="$tmp" "$tmp/Mixed39Cell4.lean"
  if [[ ${1:-} = --successor-cell ]]; then
    cd "$tmp"
    types=$(python3 - <<'CELL_TYPES'
from pathlib import Path
m=Path("frozen.bin").read_bytes()
types=[i for i in range(32) if m[4448+i]==1]
assert types==[1,*range(4,30)]
print(*types)
CELL_TYPES
)
    for t in $types; do
      python3 -B gen_cell4.py candidate.dat frozen.bin geometry_0.bin "$t"
      (cd "$leanproject"; lake env lean --root="$tmp" "$tmp/Mixed39Type$t.lean")
    done
    echo "Kernel-checked arithmetic for all 27 paths of geometry 0, bin 139."
  fi
fi
