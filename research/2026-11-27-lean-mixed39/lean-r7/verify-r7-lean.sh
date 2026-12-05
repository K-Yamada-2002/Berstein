#!/usr/bin/env bash
# Reproduce the kernel theorems and consume the released R7 inputs.
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
up="$repo/upstream/Lean"
project=$(cd -- "${LEAN_PROJECT_ROOT:-$up}" && pwd)
[[ $# == 0 || $# == 2 ]] || { echo "usage: $0 [first_geometry end_geometry]"; exit 2; }
g0=${1:-2067}
g1=${2:-2068}
[[ "$g0" =~ ^[0-9]+$ && "$g1" =~ ^[0-9]+$ ]] && ((g0<g1&&g1<=3844)) || exit 2
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
python3 -B "$repo/scripts/check_upstream.py"
pin=7b76e815972c9a1eca45f0bbe38c8147dcb451f1
git -C "$repo" cat-file -e "$pin^{commit}" || { echo 'Fetch the pinned #49 main commit first.'; exit 2; }
for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$project/$f" "$up/$f"; done
for f in Berstein/{GraphCertificate,GraphCertificateFacts,GraphNumericSound,FractionalLinear,Normalization,Markov,Replay}.lean HallRay/ContinuedFraction/{Basic,Mobius}.lean; do
    cmp "$up/$f" "$project/$f"
done
if [[ -n ${R7_WORKDIR:-} ]]; then
  mkdir -p "$R7_WORKDIR"
  tmp=$(cd -- "$R7_WORKDIR" && pwd)
else
  tmp=$(mktemp -d)
  trap 'rm -rf -- "$tmp"' EXIT
fi
mkdir -p "$tmp"/{release,data,src,overlay/HallRay/ContinuedFraction,overlay/Berstein,tape}
git -C "$repo" archive "$pin" -- research/2026-11-29-evening-palindrome research/2026-12-03-r7-closed     research/2026-12-03-w13-closed research/2026-12-04-finite-guard | tar -xf - -C "$tmp/release"
released="$tmp/release/research"
AUDIT_WORKDIR="$tmp/data" bash "$released/2026-12-03-r7-closed/verify.sh" --local-only
cp "$released/2026-11-29-evening-palindrome/src/generate-selective.py" "$tmp/data/"
cp "$here"/*.lean "$here"/fixture/*.py "$tmp/src/"
cp "$here"/../{UnrestrictedTail,FiniteGuardTree,GuardPad20,GuardSplice20,GuardSpliceRealization20}.lean "$tmp/src/"
cp "$here/../grouped/Mixed39GroupCore.lean" "$tmp/src/"
cd "$tmp/src"
python3 -B direct_cert.py "$tmp/data" > "$tmp/data/direct-chain.json"
python3 -B emit-lean.py "$tmp/data/direct-chain.json" > "$tmp/data/R7EntryData.lean"
cmp R7EntryData.lean "$tmp/data/R7EntryData.lean"
python3 -B assemble-labels.py "$tmp/data" > "$tmp/data/periodic-labels.json"
python3 -B shape-tags.py "$tmp/data"
python3 -B emit-sem-data.py "$tmp/data" > "$tmp/data/atlas.dat"
python3 -B emit-sparse-parser.py "$up/Berstein/Replay.lean" > "$tmp/data/SparseReplayInput.lean"
cmp SparseReplayInput.lean "$tmp/data/SparseReplayInput.lean"
python3 -B emit-guard-kernel.py r7
python3 -B emit-guard-total.py r7
cd "$project"
lake env lean --version | grep -F 'version 4.32.1' | grep -F 'f054605aea4b840552cca2e725580bffd1e1b704'
python3 - "$project/lake-manifest.json" <<'PY'
import json,sys
assert any(p["name"]=="mathlib" and p["rev"]=="520045ab14e26149ee970e2e617ca04b09bde5d6"
           for p in json.load(open(sys.argv[1]))["packages"])
PY
lake build Mathlib.Algebra.Order.Archimedean.Basic Mathlib.Data.List.Intervals   Mathlib.Topology.Algebra.Ring.Real Mathlib.Topology.UniformSpace.Real   Mathlib.Analysis.SpecificLimits.Basic Mathlib.Data.Nat.Fib.Basic Mathlib.Tactic.Linarith   Mathlib.Tactic.NormNum Mathlib.Tactic.FieldSimp Mathlib.Tactic.Ring Mathlib.Tactic.GCongr   Mathlib.Tactic.Positivity.Basic Berstein.GraphCertificateFacts
ov="$tmp/overlay"
cp -a "$project/.lake/build/lib/lean/Berstein/." "$ov/Berstein/"
export LEAN_PATH="$tmp/src:$ov:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
lean="$(lake env lean --print-prefix)/bin/lean"
cat > "$ov/HallRay/Basic.lean" <<'LEAN'
import Mathlib.Algebra.Order.Archimedean.Basic
import Mathlib.Data.List.Intervals
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.UniformSpace.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Data.Nat.Fib.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Positivity.Basic
LEAN
"$lean" -DautoImplicit=false --root="$ov" -o "$ov/HallRay/Basic.olean" "$ov/HallRay/Basic.lean"
for f in HallRay/ContinuedFraction/{Basic,Mobius} Berstein/{CylinderBound,Normalization,CFPrefixBounds,CFInvariant,GraphNumericSound,FractionalLinear,Markov}; do
  cp "$up/$f.lean" "$ov/$f.lean"
  "$lean" -DautoImplicit=false --root="$ov" -o "$ov/$f.olean" "$ov/$f.lean"
done
cd "$tmp/src"
for f in UnrestrictedTail FiniteGuardTree GuardPad20 GuardSplice20 GuardSpliceRealization20     PrefixPathGrowth PrefixPath PrefixSpectra DirectChart R7EntryData R7Entry     R7GuardKernel0 R7GuardKernel1 R7GuardKernel2 R7GuardKernel3 R7GuardKernel4 R7GuardKernel     SuffixTransport R7Point TernaryGraphLift TernaryGraphStep SparseGraph SparseGraphLift     SparseReplayInput Mixed39GroupCore SparseGrouped R7SparseReplay PeriodicLabels ActualShape TagPolynomial SemanticAtlas     AtlasProof AtlasTransport R7Assemble R7Receipt R7PointExact R7CrossingWitness AtlasIO; do
  "$lean" -DautoImplicit=false -o "$f.olean" "$f.lean"
done
d="$tmp/data"
"$lean" --run AtlasIO.lean "$d/candidate.dat" "$d/atlas.dat" "$d/adopted.bin"
echo '8829d56c1272eb032cc5f82c5c4f4cfa2c13ea5b1f94607bdc0149d0defb98e4  '"$up/scripts/export_graph.cpp" | sha256sum -c -
"${CXX:-c++}" -std=c++17 -O3 "$up/scripts/export_graph.cpp" -o "$tmp/export_graph"
jobs=${R7_JOBS:-1}
[[ "$jobs" =~ ^[1-8]$ ]] || { echo 'R7_JOBS must be in 1..8'; exit 2; }
mkdir -p "$tmp/log"
pids=()
for ((j=0; j<jobs; j++)); do
  begin=$((g0+(g1-g0)*j/jobs))
  end=$((g0+(g1-g0)*(j+1)/jobs))
  ((begin<end)) || continue
  (
    "$tmp/export_graph" "$d/candidate.dat" "$d/adopted.bin" "$tmp/tape" "$begin" "$end"
    "$lean" --run R7SparseReplay.lean "$d/candidate.dat" "$d/adopted.bin" "$tmp/tape" "$begin" "$end"
  ) > "$tmp/log/r7-$begin-$end.log" 2>&1 &
  pids+=("$!")
done
status=0
for pid in "${pids[@]}"; do wait "$pid" || status=1; done
for log in "$tmp"/log/r7-*.log; do tail -1 "$log"; done
((status==0)) || exit 1
if ((g0<=2067&&2067<g1)); then
  "$lean" --run R7SparseReplay.lean "$d/candidate.dat" "$d/adopted.bin" "$tmp/tape" 2067 2068 137
fi
