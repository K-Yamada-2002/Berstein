#!/usr/bin/env bash
# Usage: bash verify-gap.sh /path/to/verify-freiman-constant /path/to/Lean-project-with-Mathlib-cache [/path/to/lean] [/path/to/draft-40-sources]
set -euo pipefail
D=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
U=$(cd -- "${1:?Pass the upstream checkout}" && pwd)
P=$(cd -- "${2:?Pass the Lean project with its Mathlib cache}" && pwd)
L=${3:-lean}
G=$(cd -- "${4:-$D/..}" && pwd)
if [[ $L == */* ]]; then L=$(realpath -- "$L"); fi
mathlib=520045ab14e26149ee970e2e617ca04b09bde5d6
upstream=3d149dc34f94e67fee0bd2a9a51642a9ba8fd537
[[ $(git -C "$P/.lake/packages/mathlib" rev-parse HEAD) == "$mathlib" ]]
"$L" --version
"$L" --version | grep -F 'commit f054605aea4b840552cca2e725580bffd1e1b704' >/dev/null
W=$(mktemp -d)
trap 'rm -rf -- "$W"' EXIT
cd "$W"
unset LEAN_PATH
export LEAN_PATH="$W"
for dep in "$P"/.lake/packages/*/.lake/build/lib/lean; do LEAN_PATH="$LEAN_PATH:$dep"; done

# HallRay.Basic has no definitions upstream (only import Mathlib).
# The local import-only overlay selects the same needed lemmas without loading all Mathlib.
mkdir -p HallRay/ContinuedFraction Berstein
cp "$D/GapHallRayImports.lean" HallRay/Basic.lean
modules=(HallRay/ContinuedFraction/Basic HallRay/ContinuedFraction/Mobius
  Berstein/Markov Berstein/CFInvariant Berstein/IntervalArithmetic Berstein/CylinderBound Berstein/CFPrefixBounds)
for m in "${modules[@]}"; do git -C "$U" show "$upstream:Lean/$m.lean" >"$m.lean"; done
for m in HallRay/Basic "${modules[@]}"; do "$L" -DautoImplicit=false -o "$m.olean" "$m.lean"; done

for m in GapRecentering GapWindows GapFinite GapOrder GapGreedy GapExclusion GapTheorem GapMembership GapAlphaIdentity GapNumbers GapControls GapEndpointSplice GapEndpointCap; do
  cp "$D/$m.lean" .
  "$L" -DautoImplicit=false -o "$m.olean" "$m.lean"
done

# Pinned existing constructive Perron bridge from the enclosing draft.
for m in UnrestrictedTail FiniteGuardTree GuardPad20 GuardSplice20 GuardSpliceRealization20; do
  cp "$G/$m.lean" .
  "$L" -DautoImplicit=false -o "$m.olean" "$m.lean"
done
for m in PerronArithmetic PerronClassical; do
  cp "$G/lean-r7/$m.lean" .
  "$L" -DautoImplicit=false -o "$m.olean" "$m.lean"
done
# Verify the older alpha word transcription directly against the pinned Lean definition.
python3 - "$G/ternary-annulus/spine-452/alpha-pilot/RightPeriod.lean" "$D/GapAlphaIdentity.lean" <<'PYTHON'
import hashlib
import re
import sys
from pathlib import Path
original = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(original).hexdigest() == "2c7c7851f680aac1d16079adcae3ce69f82df77f930fea0379f6818365d6477e"
text = original.decode()
def word(name):
    w, = re.findall(r"^def " + name + r" : Word := \[([^\]]+)\]", text, re.M)
    return "".join(dict(one="1", two="2", three="3")[t.strip()] for t in w.split(","))
source = Path(sys.argv[2]).read_text()
args, = re.findall(r'def priorAlphaEntry : Entry :=\s*entry true ((?:"[1-4]+" ?){4})', source)
assert re.findall(r'"([1-4]+)"', args) == [word("leftAlphaWord"), word("period"), word("rightAlphaWord"), word("period")]
print("Prior alpha stems and period match the pinned source.")
PYTHON

for m in GapEndpointLagrange GapClassicalDigits GapClassicalExclusion GapRelease; do
  cp "$D/$m.lean" .
  "$L" -DautoImplicit=false -o "$m.olean" "$m.lean"
done
