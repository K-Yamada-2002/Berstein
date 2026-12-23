#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../../.." && pwd)
project=$(cd -- "${LEAN_PROJECT_ROOT:-"$repo/upstream/Lean"}" && pwd)
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
mode=${1:-}
case "$mode" in ""|--slice) ;; *) echo "usage: verify-grouped.sh [--slice]" >&2; exit 2;; esac
python3 -B "$repo/scripts/check_upstream.py"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
src="$repo/research/2026-11-26-atomic-floor"
old="$repo/research/2026-11-27-mixed-floor"
up="$repo/upstream/Lean"
(
 cd "$tmp"
 sed "s/('1221','1332')]/('1221','1332'),('12','12'),('11','132'),('11','133')]/" "$src/generate.py" > gen-root.py
 python3 -B gen-root.py base 1313,3131,21312 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 > gen.log
 python3 -B "$src/bands-atomic.py" base atomic
 python3 -B "$src/add-balanced.py" atomic candidate 3/2
 echo '30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2  candidate.dat' | sha256sum -c -
 python3 -B "$src/pack.py" unpack "$old/adopted.bits.xz.b64" frozen.bin    0f86154d2aa6a1986dc32e637b53506e845aac1bcba2aecdafe90aefacd33d93
 echo "8829d56c1272eb032cc5f82c5c4f4cfa2c13ea5b1f94607bdc0149d0defb98e4  $up/scripts/export_graph.cpp" | sha256sum -c -
 "${CXX:-c++}" -std=c++17 -O3 "$up/scripts/export_graph.cpp" -o export_graph
 end=1
 if [[ "$mode" == --slice ]]; then end=4; fi
 ./export_graph candidate.dat frozen.bin tape 0 "$end"
 echo 'd75cb2d3db9431213711c28da153a907bac193295e81db5e883aeaa80c66d670  tape/geometry_0.bin' | sha256sum -c -
 cp "$here"/{gen_group_pilot.py,gen_bound_pilot.py,gen_group_actual.py,GroupActual.template,ActualTransport.template} "$tmp/"
 cp "$here"/../{emit_raw.py,Mixed39Cell4.lean,Mixed39Cell4Actual.lean} "$tmp/"
 cp "$here"/{Mixed39GroupCore,Mixed39GroupRows,Mixed39GroupedGeometry,Mixed39RawBitmapSlice,Mixed39ActualStep,Mixed39ActualBins,CheckActualPilot,GroupReplay}.lean "$tmp/"
 python3 -B gen_bound_pilot.py candidate.dat frozen.bin tape/geometry_0.bin
 python3 -B gen_group_actual.py candidate.dat candidate.json
 for m in Mixed39GroupFullPilot Mixed39BoundPilot Mixed39GroupActual Mixed39ActualTransport; do cmp "$m.lean" "$here/$m.lean"; done
 echo "6f5db386e8d2e54e8d8818d7bac112357c5ae7240f37281235660706a128c641  $up/Berstein/Replay.lean" | sha256sum -c -
 python3 - "$up/Berstein/Replay.lean" <<'PY'
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
a=s.index('/-!')
b=s.index('\nend Berstein.GraphReplay')+len('\nend Berstein.GraphReplay')
Path('GroupReplayInput.lean').write_text('import Berstein.GraphCertificateFacts\n\n'+s[a:b]+'\n')
PY
)
cd "$project"
for f in lean-toolchain lake-manifest.json lakefile.toml; do cmp "$project/$f" "$up/$f"; done
for f in GraphCertificate GraphCertificateFacts FiniteCover IntervalArithmetic RatioGrid; do
  cmp "$project/Berstein/$f.lean" "$up/Berstein/$f.lean"
done
lake env lean --version | grep -F 'version 4.32.1' | grep -F 'f054605aea4b840552cca2e725580bffd1e1b704'
python3 - "$project/lake-manifest.json" <<'PY'
import json,sys
assert any(x["name"]=="mathlib" and x["rev"]=="520045ab14e26149ee970e2e617ca04b09bde5d6"
           for x in json.load(open(sys.argv[1]))["packages"])
PY
lake build Mathlib.Algebra.Order.Archimedean.Basic Mathlib.Data.List.Intervals  Mathlib.Topology.Algebra.Ring.Real Mathlib.Topology.UniformSpace.Real  Mathlib.Analysis.SpecificLimits.Basic Mathlib.Data.Nat.Fib.Basic  Mathlib.Tactic.Linarith Mathlib.Tactic.NormNum Mathlib.Tactic.FieldSimp  Mathlib.Tactic.Ring Mathlib.Tactic.GCongr Mathlib.Tactic.Positivity.Basic  Berstein.GraphCertificateFacts
overlay="$tmp/overlay"
mkdir -p "$overlay"/{HallRay/ContinuedFraction,Berstein}
cp -a "$project/.lake/build/lib/lean/Berstein/." "$overlay/Berstein/"
export LEAN_PATH="$tmp:$overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
lean="$(lake env lean --print-prefix)/bin/lean"
cat > "$overlay/HallRay/Basic.lean" <<'LEAN'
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
"$lean" -DautoImplicit=false --root="$overlay" -o "$overlay/HallRay/Basic.olean" "$overlay/HallRay/Basic.lean"
for mod in HallRay/ContinuedFraction/Basic HallRay/ContinuedFraction/Mobius Berstein/CylinderBound  Berstein/Normalization Berstein/CFPrefixBounds Berstein/CFInvariant Berstein/GraphNumericSound; do
  cp "$up/$mod.lean" "$overlay/$mod.lean"
  "$lean" -DautoImplicit=false --root="$overlay" -o "$overlay/$mod.olean" "$overlay/$mod.lean"
done
cd "$tmp"
for mod in Mixed39GroupCore Mixed39GroupRows Mixed39GroupedGeometry GroupReplayInput  Mixed39GroupFullPilot Mixed39BoundPilot Mixed39RawBitmapSlice Mixed39Cell4 Mixed39Cell4Actual Mixed39GroupActual Mixed39ActualStep \
 Mixed39ActualTransport Mixed39ActualBins; do
 "$lean" -DautoImplicit=false -o "$mod.olean" "$tmp/$mod.lean"
done
"$lean" -DautoImplicit=false --run "$tmp/CheckActualPilot.lean" candidate.dat frozen.bin tape/geometry_0.bin
if [[ "$mode" == --slice ]]; then
 "$lean" -DautoImplicit=false --run "$tmp/GroupReplay.lean" candidate.dat frozen.bin tape 0 4 original
 "$lean" -DautoImplicit=false --run "$tmp/GroupReplay.lean" candidate.dat frozen.bin tape 0 4 grouped
fi
