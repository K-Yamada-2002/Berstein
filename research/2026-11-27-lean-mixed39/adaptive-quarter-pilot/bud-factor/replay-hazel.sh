#!/usr/bin/env bash
# Reproduce the verified Hazel partial replay. Full-table replay is an
# explicit separate experiment, not performed by default.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
main=$(realpath "$1")
mathlib=$(realpath "$2")
lean=$(realpath "$3")
upstream=$(realpath "$4")
out=$(realpath -m "$5")
mode=${6:-selected}
test "$mode" = selected || test "$mode" = second || test "$mode" = full || test "$mode" = build
test "$(git -C "$main" rev-parse HEAD)" = 3dc70f67542719cef9f9ceff07a284e932ac3c45
test "$(git -C "$mathlib" rev-parse HEAD)" = 520045ab14e26149ee970e2e617ca04b09bde5d6
"$lean" --version | grep 'commit f054605aea4b840552cca2e725580bffd1e1b704'
up_pin=3d149dc34f94e67fee0bd2a9a51642a9ba8fd537
research=$(realpath "$here/../..")
mkdir "$out"
cd "$out"
mkdir -p HallRay/ContinuedFraction Berstein
cp "$here/../HallRayBasicImports.lean" HallRay/Basic.lean
for mod in HallRay/ContinuedFraction/Basic Berstein/IntervalArithmetic Berstein/FractionalLinear Berstein/Markov Berstein/CFInvariant HallRay/ContinuedFraction/Mobius Berstein/CylinderBound Berstein/CFPrefixBounds; do
  git -C "$upstream" show "$up_pin:Lean/$mod.lean" > "$mod.lean"
done
for mod in UnrestrictedTail FiniteGuardTree GuardPad20 GuardSplice20 GuardSpliceRealization20 PerronArithmetic PerronClassical; do
  src=$(find "$research" -name "$mod.lean")
  test "$(printf '%s\n' "$src" | wc -l)" -eq 1
  cp "$src" .
done
# The Bud proof infrastructure is reused, not altered.
cp "$here"/{AdaptiveWidthGeometry,AdaptiveBudPacket,AdaptiveBudSound,AdaptiveBudExtrema,AdaptiveBudShape,AdaptiveBudBellman,AdaptiveBudTailSemantics,AdaptiveBudLanguage,AdaptiveBudRoot,AdaptiveBudTransfer,AdaptiveBudLandingShape,AdaptiveBudExactAnchors,AdaptiveBudCoverTree,AdaptiveBudGuardRooted}.lean .
sed '1s/import HallRay.Basic/import AdaptiveWidthGeometry/' "$here/../AdaptiveWidthProjection.lean" > AdaptiveWidthProjection.lean
cp "$here"/{ExactTailChart,ExactTailChartSemantics,ExactTailChartShape,GuardSpliceParam,HazelPadPilot,HazelChart,HazelChartSemantics,HazelGuardSpan,HazelGuardSpanReplay,HazelEntryGeometry,HazelEntryReplay,HazelEntryReplayMain,WidthBernstein,HazelWordGeometry,HazelZeroGrowthPilot,HazelTraceCheck,HazelTraceReplay,HazelTraceSound,HazelCanonicalLanding,HazelBalancedGrowth,HazelPhysicalWords,HazelPhysicalGrowth,HazelOrientation,HazelHeightInvariant,HazelInfiniteWords,HazelLanguageConcat,HazelSumRealization,HazelComplete,HazelCachedCheck,HazelStreamReplay}.lean .
path=$(printf '%s:' "$mathlib"/.lake/build/lib/lean "$mathlib"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH=".:${path%:}"
python3 -B "$here/build-hazel-inputs.py" "$main" .
python3 -B "$here/build-hazel-chart.py" "$main" > HazelChart.generated.lean
cmp HazelChart.lean HazelChart.generated.lean
python3 -B "$here/build-hazel-guard-manifest.py" "$main" "$research/guard-tree-reference.cjs" > hazel-guard-manifest.txt
xz -dc "$here/hazel-guard-manifest.txt.xz" | cmp - hazel-guard-manifest.txt
sha256sum --check <<'DIGESTS'
8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd  hazel-chart
97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0  hazel-rows
f3c4095ae0df9907fd1f49f7086b13ae29f8cc9180131a3dfb7ac7c9a668a32e  hazel-guard-manifest.txt
DIGESTS
for mod in HallRay/Basic HallRay/ContinuedFraction/Basic Berstein/IntervalArithmetic Berstein/FractionalLinear Berstein/Markov Berstein/CFInvariant HallRay/ContinuedFraction/Mobius Berstein/CylinderBound Berstein/CFPrefixBounds UnrestrictedTail FiniteGuardTree GuardPad20 GuardSplice20 GuardSpliceRealization20 PerronArithmetic PerronClassical AdaptiveBudGuardRooted GuardSpliceParam HazelPadPilot HazelGuardSpan ExactTailChart ExactTailChartSemantics ExactTailChartShape HazelChart HazelChartSemantics AdaptiveWidthGeometry AdaptiveWidthProjection AdaptiveBudPacket AdaptiveBudSound AdaptiveBudExtrema AdaptiveBudShape AdaptiveBudBellman AdaptiveBudTailSemantics AdaptiveBudLanguage AdaptiveBudRoot AdaptiveBudTransfer AdaptiveBudLandingShape AdaptiveBudExactAnchors AdaptiveBudCoverTree HazelEntryGeometry HazelEntryReplay WidthBernstein HazelWordGeometry HazelZeroGrowthPilot HazelTraceCheck HazelTraceSound HazelCanonicalLanding HazelBalancedGrowth HazelPhysicalWords HazelPhysicalGrowth HazelOrientation HazelHeightInvariant HazelInfiniteWords HazelLanguageConcat HazelSumRealization HazelComplete HazelCachedCheck HazelStreamReplay; do
  echo "compile $mod"
  "$lean" -o "$mod.olean" "$mod.lean"
done
if test "$mode" = build; then exit 0; fi
"$lean" --run HazelGuardSpanReplay.lean hazel-guard-manifest.txt
python3 -B "$here/mutate-hazel-guard.py" hazel-guard-manifest.txt "$lean" HazelGuardSpanReplay.lean
"$lean" --run HazelEntryReplayMain.lean hazel-guard-manifest.txt hazel-rows
awk 'NR%42==1 {print $1}' hazel-guard-manifest.txt | sort -nu > entry-row-ids.txt
python3 -B "$here/emit-hazel-trace.py" "$main/research/2026-12-20-width/verify.cpp" --runtime-ids bernstein > emitter.cpp
"${CXX:-c++}" -std=c++17 -O3 emitter.cpp -o emitter
./emitter hazel-chart hazel-rows 16 8 entry-row-ids.txt > entry.trace 2> entry-emitter.json
sha256sum --check <<'DIGESTS'
3fc8143cccc067b57ec0cc8ef56b6f1b954117b03d11b5355fb1e930bd2f16f7  entry-row-ids.txt
97502da57999bbdaf0a1b5c2c8feb2778b2322b7b40c438067f8e86da62ad6a1  entry.trace
DIGESTS
"$lean" --run HazelStreamReplay.lean hazel-rows hazel-chart entry.trace entry-row-ids.txt 16 selected-cached hazel-guard-manifest.txt
python3 -B "$here/trace-dependencies.py" entry.trace 62405 > root-first-dependency-ids.txt
./emitter hazel-chart hazel-rows 16 8 root-first-dependency-ids.txt > root-deps.trace 2> root-deps-emitter.json
"$lean" --run HazelStreamReplay.lean hazel-rows hazel-chart root-deps.trace root-first-dependency-ids.txt 16 selected-cached
printf "62405\n" > root.ids
./emitter hazel-chart hazel-rows 16 8 root.ids > root.trace 2> root-emitter.json
python3 -B "$here/mutate-hazel-trace.py" "$lean" HazelStreamReplay.lean hazel-rows hazel-chart root.trace root.ids
if test "$mode" = second || test "$mode" = full; then
  python3 -B "$here/emit-hazel-trace.py" "$main/research/2026-12-20-width/verify.cpp" --runtime-ids bernstein-tight > tight-emitter.cpp
  "${CXX:-c++}" -std=c++17 -O3 tight-emitter.cpp -o tight-emitter
fi
if test "$mode" = second; then
  python3 -B "$here/trace-dependencies.py" root-deps.trace > root-second-dependency-ids.txt
  ./tight-emitter hazel-chart hazel-rows 16 8 root-second-dependency-ids.txt > root-second.trace 2> root-second-emitter.json
  "$lean" --run HazelStreamReplay.lean hazel-rows hazel-chart root-second.trace root-second-dependency-ids.txt 16 selected-cached
fi
if test "$mode" = full; then
  # Not yet verified. This mode may fail when the certificate generator
  # cannot close a row at this refinement. It deliberately fails closed.
  # Streaming avoids a gigantic on-disk donor trace. Both processes must pass.
  mkfifo full.trace
  ./tight-emitter hazel-chart hazel-rows 16 8 nonempty-ids.txt > full.trace 2> full-emitter.json &
  pid=$!
  trap 'kill "$pid" 2>/dev/null || true; rm -f full.trace' EXIT
  "$lean" --run HazelStreamReplay.lean hazel-rows hazel-chart full.trace nonempty-ids.txt 16 full-cached hazel-guard-manifest.txt
  wait "$pid"
fi
