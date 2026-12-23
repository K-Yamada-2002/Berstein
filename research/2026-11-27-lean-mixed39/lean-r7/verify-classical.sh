#!/usr/bin/env bash
# Rebuild the classical bridge and both interval implications at the same pins.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
project=$(cd -- "${LEAN_PROJECT_ROOT:-"$repo/upstream/Lean"}" && pwd)
tmp=$(cd -- "${R7_WORKDIR:?Run both semantic scripts with R7_WORKDIR retained first}" && pwd)
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
test -f "$tmp/src/TernaryMarkovReceipt.olean"
cd -- "$project"
lake env lean --version | grep -F 'version 4.32.1' | grep -F 'f054605aea4b840552cca2e725580bffd1e1b704'
python3 - "$project/lake-manifest.json" <<'PY'
import json,sys
assert any(p["name"]=="mathlib" and p["rev"]=="520045ab14e26149ee970e2e617ca04b09bde5d6"
           for p in json.load(open(sys.argv[1]))["packages"])
PY
lake build Mathlib.NumberTheory.DiophantineApproximation.Basic
lean="$(lake env lean --print-prefix)/bin/lean"
export LEAN_PATH="$tmp/src:$tmp/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
cd "$tmp/src"
for name in PerronArithmetic PerronClassical PerronDefinitions PerronReceipts; do
  cp "$here/$name.lean" .
  "$lean" -DautoImplicit=false -o "$name.olean" "$name.lean"
done
