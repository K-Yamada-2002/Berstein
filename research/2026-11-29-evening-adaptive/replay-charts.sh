#!/usr/bin/env bash
# Prepare the standard discovery charts in a local output directory; no git writes.
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd)
P=$(cd "$R/../2026-11-28-evening-lower-charts/src" && pwd)
O=$(realpath -m "$1")
mkdir -p "$O"/{old,alternate,relax,mixed}
gen(){
  local name=$1 bans=$2
  (cd "$O/$name"; python "$P/generate-selective.py" base "$bans" --shape-steps 10
   python "$P/bands-atomic.py" base atom
   python "$P/add-balanced.py" atom candidate 3/2
   python "$P/ratio-grid.py" candidate)
}
gen old 131,132,231
gen alternate 131,213,312,313
gen relax 131,2132,2312,2313,3132
(cd "$O/mixed"; python "$R/src/build-mixed.py" ../old/candidate ../alternate/candidate candidate; python "$P/ratio-grid.py" candidate)
(cd "$O/alternate"
 python - <<'PY'
from pathlib import Path
u=Path("candidate.dat").read_text().splitlines()[0].split()
Path("format-probe.bin").write_bytes(bytes(int(u[1])**2 * (int(u[4])-int(u[3])+1)*int(u[5])))
PY
 python "$R/src/refine_ratio.py" candidate fine format-probe.bin fine.format-probe.bin
 python "$R/src/atom64.py" candidate b64 format-probe.bin b64.format-probe.bin)
printf 'For the palindrome, see the preceding 15 JST setup and terminal checkpoint.\n'
