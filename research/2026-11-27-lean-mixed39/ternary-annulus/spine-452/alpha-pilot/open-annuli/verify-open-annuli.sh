#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C LEAN_NUM_THREADS=1
here="$(cd -- "$(dirname -- "$0")" && pwd)"
test "$#" -eq 5
src="$(cd -- "$1" && pwd)"
spectra="$(cd -- "$2" && pwd)"
guard="$(cd -- "$3" && pwd)"
data="$(cd -- "$4" && pwd)"
mkdir -p "$5"
build="$(cd -- "$5" && pwd)"
export LEAN_PATH="$build:$guard:$spectra:${LEAN_PATH:?Point to the pinned #40 overlay}"
lean --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
test "$(git -C "$src" rev-parse HEAD)" = 083669d57547acfb40c0aeb1a02b257acd90ace1
(cd "$data"; sha256sum -c "$here/../fixed-collar/right-length4.sha256")
right="$src/research/2026-11-23-right-of-452"
cd "$build"
cp "$here/"{RightPeriodNormalization,ExactAnnulusEntry,RightNormalizedGlue,AnnulusShapeBridge,AnnulusScaleSeed,AnnulusScaleAddress,AnnulusScaleRatioGate,AnnulusScaleHeightGate,AnnulusScaleChainGate,AnnulusSeedTemplate,RightAnnulusRelease,AnnulusPeriodAddressIO,RightAnnulusFullIO}.lean .
PYTHONPATH="$here/../fixed-collar/spectra" python3 -B "$here/emit-period-addresses.py" "$right/fixed-prefix-bridge.mjs" "$right/exact-annulus.mjs" "$data" > AnnulusPeriodSeeds.lean
sha256sum -c "$here/open-generated.sha256"
for m in RightPeriodNormalization ExactAnnulusEntry RightNormalizedGlue AnnulusShapeBridge AnnulusScaleSeed \
    AnnulusScaleAddress AnnulusScaleRatioGate AnnulusScaleHeightGate AnnulusScaleChainGate AnnulusSeedTemplate \
    RightAnnulusRelease AnnulusPeriodSeeds; do
  lean -DautoImplicit=false -o "$m.olean" "$m.lean"
done
lean --run AnnulusPeriodAddressIO.lean "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
lean --run RightAnnulusFullIO.lean "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
