#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C LEAN_NUM_THREADS=1
here="$(cd -- "$(dirname -- "$0")" && pwd)"
test "$#" -eq 4
src="$(cd -- "$1" && pwd)"     # frozen numerical main checkout
proof="$(cd -- "$2" && pwd)"   # private #40 research/2026-11-27-lean-mixed39
data="$(cd -- "$3" && pwd)"    # prepared 30-state length-four graph + atlas
mkdir -p "$4"
build="$(cd -- "$4" && pwd)"
export LEAN_PATH="$build:${LEAN_PATH:?Use the already built #40 proof overlay}"
lean --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
test "$(git -C "$src" rev-parse HEAD)" = 083669d57547acfb40c0aeb1a02b257acd90ace1
(cd "$data"; sha256sum -c "$here/right-length4.sha256")
right="$src/research/2026-11-23-right-of-452"
cd "$build"
cp "$here/"{FixedExceptionSuffix,FixedExceptionAtlas,FixedExceptionRows,FixedExceptionLimit,FixedExceptionRoots,RightFixedAccept,RightFixedEntryIO}.lean .
python3 -B "$here/propose-row-trace.py" "$proof/lean-r7/TernaryGraphStep.lean" "$proof/lean-r7/SparseGrouped.lean" > FixedExceptionTraced.lean
python3 -B "$here/propose-path-with-prefixes.py" "$proof/lean-r7/PrefixPath.lean" > PathWithPrefixes.lean
python3 -B "$here/propose-addressed-root.py" "$proof/ternary-annulus/TernaryAnnulusWide.lean" > FixedExceptionAddressed.lean
python3 -B "$here/propose-right-collars.py" "$right/fixed-prefix-bridge.mjs" "$right/exact-annulus.mjs" "$data/candidate.meta.json" > RightGraftCollars.lean
python3 -B "$here/propose-right-entries.py" "$data" "$proof/ternary-annulus/fixtures/emit-atlas.py" \
  "$right/fixed-prefix-bridge.mjs" "$right/exact-annulus.mjs" > RightFixedEntries.lean
sha256sum -c "$here/generated.sha256"
for m in FixedExceptionSuffix FixedExceptionAtlas FixedExceptionTraced FixedExceptionRows \
        PathWithPrefixes FixedExceptionLimit FixedExceptionAddressed FixedExceptionRoots \
        RightGraftCollars RightFixedEntries RightFixedAccept; do
  lean -DautoImplicit=false -o "$m.olean" "$m.lean"
done
lean --run RightFixedEntryIO.lean "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
