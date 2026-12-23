#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
project=$(cd -- "${LEAN_PROJECT_ROOT:-"$repo/upstream/Lean"}" && pwd)
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
python3 -B "$repo/scripts/check_upstream.py"
while IFS= read -r file; do
  cmp "$repo/upstream/$file" "$project/${file#Lean/}"
done < <(git -C "$repo/upstream" ls-files 'Lean/*.lean')
for file in lean-toolchain lakefile.toml lake-manifest.json; do
  cmp "$repo/upstream/Lean/$file" "$project/$file"
done
mode=${1:-}
case "$mode" in ""|--narrow-imports) ;; *) echo "usage: $0 [--narrow-imports]" >&2; exit 2;; esac
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$project"
lake env lean --version | grep -F 'version 4.32.1' | grep -F 'f054605aea4b840552cca2e725580bffd1e1b704'
python3 - "$project/lake-manifest.json" <<'PIN'
import json,sys
assert any(p["name"] == "mathlib" and p["rev"] == "520045ab14e26149ee970e2e617ca04b09bde5d6" for p in json.load(open(sys.argv[1]))["packages"])
PIN
src="$repo/research/2026-11-26-atomic-floor"
(
  cd "$tmp"
  sed "s/('1221','1332')]/('1221','1332'),('12','12'),('11','132'),('11','133')]/" "$src/generate.py" > gen_root.py
  python3 -B gen_root.py base 1313,3131,21312 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10
  python3 -B "$src/bands-atomic.py" base atomic
  python3 -B "$src/add-balanced.py" atomic candidate 3/2
  python3 -B "$here/check_tag_trace.py"
  python3 -B "$here/emit_tag_rows.py"
  cmp Mixed39TagTable.lean "$here/Mixed39TagTable.lean"
  archive="$repo/research/2026-11-27-mixed-floor/grouped-roots.json"
  python3 -B "$here/emit_shape.py" candidate.dat candidate.json "$archive"
  python3 -B "$here/emit_derivative.py" candidate.dat candidate.json "$archive" Mixed39ShapeTable.lean
  python3 -B "$here/emit_attainability.py" candidate.json
  python3 -B "$here/emit_raw.py" candidate.dat candidate.json
)
if [[ "$mode" = --narrow-imports ]]; then
  # Only the three narrow import copies are generated in a temporary directory.
  # Reuse the exact theorem bodies from the pinned upstream sources.
  lake build Mathlib.Algebra.Order.Archimedean.Basic Mathlib.Data.List.Intervals \
    Mathlib.Topology.Algebra.Ring.Real Mathlib.Topology.UniformSpace.Real \
    Mathlib.Analysis.SpecificLimits.Basic Mathlib.Data.Nat.Fib.Basic \
    Mathlib.Tactic.Linarith Mathlib.Tactic.NormNum Mathlib.Tactic.FieldSimp \
    Mathlib.Tactic.Ring Mathlib.Tactic.GCongr Mathlib.Tactic.Positivity.Basic \
    Mathlib.Tactic.LinearCombination Berstein.GraphCertificateFacts
  overlay="$tmp/overlay"
  mkdir -p "$overlay"/{HallRay/ContinuedFraction,Berstein,Freiman}
  cp -a "$project/.lake/build/lib/lean/Berstein/." "$overlay/Berstein/"
  export LEAN_PATH="$tmp:$overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
  cat > "$overlay/HallRay/Basic.lean" <<'IMPORTS'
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
IMPORTS
  lean -DautoImplicit=false --root="$overlay" -o "$overlay/HallRay/Basic.olean" "$overlay/HallRay/Basic.lean"
  for mod in HallRay/ContinuedFraction/Basic HallRay/ContinuedFraction/Mobius HallRay/ContinuedFraction/PrefixGrowth \
     Berstein/CFInvariant Berstein/CylinderBound Berstein/Normalization Berstein/CFPrefixBounds \
     Berstein/GraphNumericSound Berstein/Markov Berstein/FractionalLinear; do
    lean -DautoImplicit=false -o "$overlay/$mod.olean" "$mod.lean"
  done
  {
    echo 'import Berstein.Normalization'
    echo 'import Berstein.SemanticCheck'
    echo 'import Berstein.FractionalLinear'
    echo 'import HallRay.ContinuedFraction.PrefixGrowth'
    echo 'namespace Berstein.GraphMeaning'
    echo 'open HallRay.ContinuedFraction'
    sed -n '/^theorem coeffs_map/,/^theorem derivativeDen_eval/{ /^theorem derivativeDen_eval/d; p; }' Berstein/SemanticTransport.lean
    sed -n '/^theorem scale_append_ratio/,/^\/-- Checked derivative/{ /^\/-- Checked derivative/d; p; }' Berstein/SemanticTransport.lean
    echo 'end Berstein.GraphMeaning'
  } > "$overlay/Berstein/SemanticTransport.lean"
  {
    echo 'import Berstein.Markov'
    sed -n '/Center dominance/,/Root-specific filling/{ /Root-specific filling/d; p; }' Freiman/Markov.lean
    echo 'end Freiman'
  } > "$overlay/Freiman/Markov.lean"
  for mod in Berstein/SemanticTransport Freiman/Markov; do
    lean -DautoImplicit=false --root="$overlay" -o "$overlay/$mod.olean" "$overlay/$mod.lean"
  done
else
  lake build Berstein.GraphNumericSound Berstein.CFPrefixBounds Berstein.CFInvariant \
    Berstein.GraphCertificateFacts Berstein.SemanticTransport Freiman.Markov Mathlib.Tactic.LinearCombination
  export LEAN_PATH="$tmp:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
fi

for mod in Mixed39Cell4 Mixed39Cell4Actual Mixed39Guard Mixed39FiniteGuard Mixed39SpliceIndex \
  Mixed39SplicePad Mixed39SpliceAnalytic Mixed39SpliceDigits Mixed39SpliceSeam Mixed39SpliceLegal \
  Mixed39Growth Mixed39CompactBridge Mixed39Markov Mixed39SpectralBridge \
  Mixed39TagTrace Mixed39TagTable Mixed39TagActual Mixed39TagBounds; do
  cp "$here/$mod.lean" "$tmp/$mod.lean"
  lean -DautoImplicit=false --root="$tmp" -o "$tmp/$mod.olean" "$tmp/$mod.lean" | tee -a "$tmp/axioms.log"
done
cp "$here/Mixed39Shape.lean" "$here/Mixed39Untagged.lean" "$tmp/"
for mod in Mixed39ShapeTable Mixed39Shape Mixed39Untagged Mixed39UntaggedAnchors; do
  lean -DautoImplicit=false --root="$tmp" -o "$tmp/$mod.olean" "$tmp/$mod.lean" | tee -a "$tmp/axioms.log"
done
# Compile separate generated declarations to bound the size of each kernel decision.
for file in "$tmp"/Mixed39UntaggedSide[0-9][0-9].lean; do
  lean -DautoImplicit=false --root="$tmp" -o "${file%.lean}.olean" "$file" | tee -a "$tmp/axioms.log"
done
# Raw periods are attached to actual streams, not assumed to be global extrema.
for mod in Mixed39RawCore Mixed39RawLegal Mixed39RawContexts Mixed39RawAttained Mixed39RawOrder Mixed39RawMove; do
  if [[ -f "$here/$mod.lean" ]]; then cp "$here/$mod.lean" "$tmp/$mod.lean"; fi
  lean -DautoImplicit=false --root="$tmp" -o "$tmp/$mod.olean" "$tmp/$mod.lean" | tee -a "$tmp/axioms.log"
done
# Small batches of deduplicated records keep kernel reduction bounded.
for file in "$tmp"/Mixed39RawBounds[0-9][0-9].lean "$tmp"/Mixed39RawMoves[0-9][0-9].lean; do
  lean -DautoImplicit=false --root="$tmp" -o "${file%.lean}.olean" "$file" | tee -a "$tmp/axioms.log"
done
if grep -E 'sorryAx|Lean\.ofReduceBool' "$tmp/axioms.log"; then
  exit 1
fi
