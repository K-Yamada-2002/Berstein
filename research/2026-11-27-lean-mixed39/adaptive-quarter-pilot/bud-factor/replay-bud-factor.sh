#!/usr/bin/env bash
# Run with main checkout, pinned Mathlib checkout, Lean binary, and upstream checkout.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
main=$(realpath "$1")
mathlib=$(realpath "$2")
lean=$(realpath "$3")
upstream=$(realpath "$4")
test "$(git -C "$upstream" rev-parse HEAD)" = 3d149dc34f94e67fee0bd2a9a51642a9ba8fd537
test "$(git -C "$main" rev-parse HEAD)" = bf34db7ee7ca3d090256984c4760219d291be32a
test "$(git -C "$mathlib" rev-parse HEAD)" = 520045ab14e26149ee970e2e617ca04b09bde5d6
"$lean" --version | grep 'commit f054605aea4b840552cca2e725580bffd1e1b704'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
cp "$here"/{build_chart.py,exact_packet.py,emit_packet.py} .
python3 -B build_chart.py "$main"
sha256sum --check <<'DIGESTS'
4484f60cd7d2f8dc9247668c0a6ac3cf57d5eb5d10d6aec2d8170bb33d1c963b  chart
cfb543cb728aacae1c6bda499b8ee18ee99cd20d0711a572f31bee4376d909dc  rows
DIGESTS
python3 -B exact_packet.py
python3 -B emit_packet.py > AdaptiveBudPacket.lean
cmp "$here/AdaptiveBudPacket.lean" AdaptiveBudPacket.lean
python3 -B "$here/factor-verifier.py" "$main/research/2026-12-20-width/verify.cpp" > factor-verify.cpp
sha256sum --check <<'DIGESTS'
488cb5e8db8a3d8f487fa3846b8f4a7dbce0126eded18973879fbd8f1678a7b5  factor-verify.cpp
DIGESTS
"${CXX:-c++}" -std=c++17 -O3 factor-verify.cpp -o factor-verify
# A rejection control: the depth-5 derivative-free checker does not close.
if ./factor-verify chart rows 16 5 > rejected.json 2> rejected.log; then
  echo 'unexpected depth-5 acceptance' >&2; exit 1
else
  test "$?" = 2
fi
cmp "$here/factor-receipt.json" rejected.json
./factor-verify chart rows 16 7 | diff -u "$here/factor-positive-depth7.json" -
# Export positive useful donors only and independently replay all
# covering leaves using exact fractions, not the original search.
cp "$here"/{replay-factor-trace.py,mutate-factor-trace.py} .
python3 "$here/emit-factor-trace.py" factor-verify.cpp > trace.cpp
"${CXX:-c++}" -std=c++17 -O3 trace.cpp -o trace
./trace chart rows 16 7 > bud-factor.trace 2> trace-receipt.json
cmp trace-receipt.json "$here/factor-positive-depth7.json"
sha256sum --check <<'DIGESTS'
0a8c897bef6794ea919c727ff8c998ca34fb5649eec58eeaa2fec0afc607a054  bud-factor.trace
DIGESTS
python3 -B replay-factor-trace.py bud-factor.trace | diff -u "$here/exact-trace-receipt.json" -
python3 -B mutate-factor-trace.py bud-factor.trace | diff -u "$here/trace-mutations.json" -
cp "$here"/{AdaptiveWidthGeometry,AdaptiveBudSound,AdaptiveBudExtrema,AdaptiveBudShape,AdaptiveBudBellman,AdaptiveBudTailSemantics,AdaptiveBudLanguage,AdaptiveBudRoot,AdaptiveBudTransfer,AdaptiveBudLandingShape,AdaptiveBudExactAnchors,AdaptiveBudCoverTree,AdaptiveBudLegalHull,AdaptiveBudTraceCheck,AdaptiveBudTraceSound,AdaptiveBudCanonicalLanding,AdaptiveBudBalancedGrowth,AdaptiveBudPhysicalWords,AdaptiveBudPhysicalGrowth,AdaptiveBudOrientation,AdaptiveBudHeightInvariant,AdaptiveBudInfiniteWords,AdaptiveBudLanguageConcat,AdaptiveBudSumRealization}.lean .
# Reuse the previous weighted-projection proof unchanged apart from the
# umbrella import; the identical proof is also built by verify-lean.sh.
sed '1s/import HallRay.Basic/import AdaptiveWidthGeometry/' "$here/../AdaptiveWidthProjection.lean" > AdaptiveWidthProjection.lean
path=$(printf '%s:' "$mathlib"/.lake/build/lib/lean "$mathlib"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH=".:${path%:}"
for mod in AdaptiveWidthGeometry AdaptiveWidthProjection AdaptiveBudPacket AdaptiveBudSound AdaptiveBudExtrema AdaptiveBudShape; do
  "$lean" -o "$mod.olean" "$mod.lean"
done

mkdir -p HallRay/ContinuedFraction
cp "$here/../HallRayBasicImports.lean" HallRay/Basic.lean
git -C "$upstream" show HEAD:Lean/HallRay/ContinuedFraction/Basic.lean > HallRay/ContinuedFraction/Basic.lean
for mod in HallRay/Basic HallRay/ContinuedFraction/Basic AdaptiveBudBellman AdaptiveBudTailSemantics AdaptiveBudLanguage AdaptiveBudRoot AdaptiveBudTransfer AdaptiveBudLandingShape AdaptiveBudExactAnchors AdaptiveBudCoverTree AdaptiveBudLegalHull AdaptiveBudTraceCheck AdaptiveBudTraceSound AdaptiveBudCanonicalLanding AdaptiveBudBalancedGrowth AdaptiveBudPhysicalWords AdaptiveBudPhysicalGrowth AdaptiveBudOrientation AdaptiveBudHeightInvariant AdaptiveBudInfiniteWords AdaptiveBudLanguageConcat AdaptiveBudSumRealization; do
  "$lean" -o "$mod.olean" "$mod.lean"
done
"$lean" --run AdaptiveBudTraceCheck.lean rows chart bud-factor.trace | diff -u "$here/lean-trace-receipt.txt" -
python3 -B mutate-factor-trace.py bud-factor.trace "$lean" | diff -u "$here/lean-trace-mutations2.json" -

# The physical realization is connected to actual Markov membership and
# classical rational-approximation Lagrange membership by the existing
# noncentral guard, padding, splice and Perron proofs.
for mod in Berstein/IntervalArithmetic Berstein/FractionalLinear Berstein/Markov Berstein/CFInvariant HallRay/ContinuedFraction/Mobius Berstein/CylinderBound Berstein/CFPrefixBounds; do
  mkdir -p "$(dirname "$mod")"
  git -C "$upstream" show HEAD:Lean/"$mod".lean > "$mod.lean"
  "$lean" -o "$mod.olean" "$mod.lean"
done
research=$(realpath "$here/../..")
for mod in UnrestrictedTail FiniteGuardTree GuardPad20 GuardSplice20 GuardSpliceRealization20 PerronArithmetic PerronClassical; do
  src=$(find "$research" -name "$mod.lean")
  test "$(printf '%s\n' "$src" | wc -l)" -eq 1
  cp "$src" .
  "$lean" -o "$mod.olean" "$mod.lean"
done
# Reuse exactly the root-only portion of the existing generic theorem file.
root_source=$(find "$research" -name PrefixSpectra.lean)
{
  printf 'import GuardSpliceRealization20\nimport Berstein.Markov\n'
  sed -n '/^namespace Berstein.PrefixPath/,/^\/-- The final analytic bridge/{ /^\/-- The final analytic bridge/d; p; }' "$root_source"
  echo 'end Berstein.PrefixPath'
} > AdaptiveBudGuardRooted.lean
cmp "$here/AdaptiveBudGuardRooted.lean" AdaptiveBudGuardRooted.lean
cp "$here"/{AdaptiveBudGuardCases,AdaptiveBudSpectra,AdaptiveBudEntryBand,AdaptiveBudEntryArithmetic}.lean .
for mod in AdaptiveBudGuardRooted AdaptiveBudGuardCases AdaptiveBudSpectra AdaptiveBudEntryBand AdaptiveBudEntryArithmetic; do
  "$lean" -o "$mod.olean" "$mod.lean"
done

cp "$here"/{AdaptiveBudSpan,AdaptiveBudSpanReplay}.lean .
python3 -B "$here/build-span-manifest.py" "$main" "$research/guard-tree-reference.cjs" > entry-manifest.txt
cmp "$here/entry-manifest.txt" entry-manifest.txt
sha256sum --check <<'DIGEST'
c12c337026078df5109982e7d034390f83166c20ce20770ce20550fb2ad8be68  entry-manifest.txt
DIGEST
"$lean" -o AdaptiveBudSpan.olean AdaptiveBudSpan.lean
"$lean" AdaptiveBudSpanReplay.lean | diff -u "$here/span-receipt.txt" -
python3 -B "$here/mutate-span.py" "$lean" | diff -u "$here/span-mutations.txt" -
