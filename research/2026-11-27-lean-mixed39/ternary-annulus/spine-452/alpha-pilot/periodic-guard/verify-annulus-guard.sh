#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C LEAN_NUM_THREADS=1
here="$(cd -- "$(dirname -- "$0")" && pwd)"
test "$#" -eq 3
src="$(cd -- "$1" && pwd)"     # frozen numerical checkout
spectra="$(cd -- "$2" && pwd)" # built verify-right-spectra output
mkdir -p "$3"
build="$(cd -- "$3" && pwd)"
export LEAN_PATH="$build:$spectra:${LEAN_PATH:?Point to the #40 overlay}"
lean --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
test "$(git -C "$src" rev-parse HEAD)" = 083669d57547acfb40c0aeb1a02b257acd90ace1
right="$src/research/2026-11-23-right-of-452"
cd "$build"
cp "$here/"{AnnulusWindowPilot,AnnulusStreamWindow,AnnulusGuardTransfer,AnnulusCollarTransfer,AnnulusTemplate,AnnulusFamilySpectra,RightAnnulusReferenceIO}.lean .
PYTHONPATH="$here/../fixed-collar/spectra" python3 -B "$here/emit-annulus-references.py" "$right/fixed-prefix-bridge.mjs" "$right/exact-annulus.mjs" > reference-counts.ndjson
sha256sum -c "$here/reference-generated.sha256"
for m in AnnulusWindowPilot AnnulusStreamWindow AnnulusGuardTransfer AnnulusCollarTransfer AnnulusTemplate AnnulusFamilySpectra \
    RightAnnulusReference1 RightAnnulusReference2 RightAnnulusReference3 RightAnnulusReference4 RightAnnulusReference5 RightAnnulusTemplates; do
  lean -DautoImplicit=false -o "$m.olean" "$m.lean"
done
lean --run RightAnnulusReferenceIO.lean
