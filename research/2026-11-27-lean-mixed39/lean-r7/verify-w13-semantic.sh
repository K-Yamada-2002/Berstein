#!/usr/bin/env bash
# Verify the W13 finite symbolic atlas, five physical roots, guards, and
# the conditional graph-to-spectrum theorem. No full W13 table replay.
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
project=$(cd -- "${LEAN_PROJECT_ROOT:-"$repo/upstream/Lean"}" && pwd)
tmp=$(cd -- "${R7_WORKDIR:?Run verify-r7-lean.sh with R7_WORKDIR retained first}" && pwd)
rel="$tmp/release/research"
work="$tmp/w13-data"
mkdir -p "$work"
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
test -f "$tmp/src/R7Receipt.olean"
AUDIT_WORKDIR="$work" bash "$rel/2026-12-03-w13-closed/verify.sh" --local-only
cp "$rel/2026-11-29-evening-palindrome/src/generate-selective.py" "$work/"
cd "$tmp/src"
cp "$here"/*.lean "$here"/fixture/*.py .
python3 -B assemble-labels.py "$work" > "$work/periodic-labels.json"
python3 -B shape-tags.py "$work"
python3 -B emit-sem-data.py "$work" > "$work/atlas.dat"
python3 -B emit-w13-root.py "$work" > "$work/W13RootData.lean"
cmp W13RootData.lean "$work/W13RootData.lean"
python3 -B emit-guard-kernel.py w13
parts=$(python3 -B emit-w13-bulk-chunks.py FiniteGuardTree.lean)
cd "$project"
lake env lean --version | grep -F 'version 4.32.1' | grep -F 'f054605aea4b840552cca2e725580bffd1e1b704'
export LEAN_PATH="$tmp/src:$tmp/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
lean="$(lake env lean --print-prefix)/bin/lean"
cd "$tmp/src"
modules=(FastGuardBase GuardEncoding GuardWitnessBridge)
for ((i=0;i<parts;i++)); do modules+=("W13Chunk$i"); done
modules+=(W13BulkCore W13DepthOnly W13BulkWitness)
for i in {0..4}; do modules+=("W13GuardKernel$i"); done
modules+=(W13GuardKernel ProfilePaths RootBridge W13RootData W13Assemble W13Receipt ReleasedOverlap TernaryMarkovReceipt W13Point W13AtlasIO)
for f in "${modules[@]}"; do
    "$lean" -DautoImplicit=false -o "$f.olean" "$f.lean"
done
"$lean" --run W13AtlasIO.lean "$work/candidate.dat" "$work/atlas.dat" "$work/adopted.bin"
