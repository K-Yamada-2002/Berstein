#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C LEAN_NUM_THREADS=1
here="$(cd -- "$(dirname -- "$0")" && pwd)"
test "$#" -eq 4
src="$(cd -- "$1" && pwd)"   # frozen numerical checkout (see README)
proof="$(cd -- "$2" && pwd)" # private proof research folder
data="$(cd -- "$3" && pwd)"  # graph, mask, atlas already prepared
mkdir -p "$4"
build="$(cd -- "$4" && pwd)"
export LEAN_PATH="$build:${LEAN_PATH:?Build the pinned #40 overlay first}"
lean --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
test "$(git -C "$src" rev-parse HEAD)" = 083669d57547acfb40c0aeb1a02b257acd90ace1
(cd "$data"; sha256sum -c "$here/../right-length4.sha256")
right="$src/research/2026-11-23-right-of-452"
cd "$build"
cp "$here/"{RightSpliceBulk,ProtectedRightGuard,RightGuardAll,RightGuardArms,RightGuardPad,RightSpliceGeometry,RightFixedSpectra,RightGuardControls,RightGuardShift,RightFixedJoined,RightFixedJoinedIO}.lean .
python3 -B "$here/explore_guard.py" "$right/fixed-prefix-bridge.mjs" "$right/exact-annulus.mjs" guards.json
echo "1e9754a42688757425710710e62e9432df6fa610fc77fba6f99ea8ea4fd4dda7  guards.json" | sha256sum -c
python3 -B "$here/emit-right-guard.py" guards.json .
# Reproduce the established collar and entry phase, including mutations.
# Its historical collar generator expects the original basename geometry.meta.json.
# Keep the prepared data directory read-only and supply that basename only in build/.
cp "$here/../"{FixedExceptionSuffix,FixedExceptionAtlas,FixedExceptionRows,FixedExceptionLimit,FixedExceptionRoots,RightFixedAccept}.lean .
ln -sf "$data/candidate.meta.json" geometry.meta.json
python3 -B "$here/../propose-row-trace.py" "$proof/lean-r7/TernaryGraphStep.lean" "$proof/lean-r7/SparseGrouped.lean" > FixedExceptionTraced.lean
python3 -B "$here/../propose-path-with-prefixes.py" "$proof/lean-r7/PrefixPath.lean" > PathWithPrefixes.lean
python3 -B "$here/../propose-addressed-root.py" "$proof/ternary-annulus/TernaryAnnulusWide.lean" > FixedExceptionAddressed.lean
python3 -B "$here/../propose-right-collars.py" "$right/fixed-prefix-bridge.mjs" "$right/exact-annulus.mjs" geometry.meta.json > RightGraftCollars.lean
python3 -B "$here/../propose-right-entries.py" "$data" "$proof/ternary-annulus/fixtures/emit-atlas.py" \
  "$right/fixed-prefix-bridge.mjs" "$right/exact-annulus.mjs" > RightFixedEntries.lean
sha256sum -c "$here/../generated.sha256"
for m in FixedExceptionSuffix FixedExceptionAtlas FixedExceptionTraced FixedExceptionRows PathWithPrefixes \
    FixedExceptionLimit FixedExceptionAddressed FixedExceptionRoots RightGraftCollars RightFixedEntries RightFixedAccept \
    RightSpliceBulk ProtectedRightGuard RightGuardAll RightGuardArms RightGuardPad RightSpliceGeometry \
    RightFixedSpectra RightGuardControls RightGuardShift; do
    lean -DautoImplicit=false -o "$m.olean" "$m.lean"
done
for f in RightFixedGuardPart*.lean; do
    lean -DautoImplicit=false -o "${f%.lean}.olean" "$f"
done
lean -DautoImplicit=false -o RightFixedGuardData.olean RightFixedGuardData.lean
lean -DautoImplicit=false -o RightFixedJoined.olean RightFixedJoined.lean
lean --run RightFixedJoinedIO.lean "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
