#!/bin/bash
# This optional replay emits hundreds of MB of temporary witnesses.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd); R=$(realpath "$1")
W=$(realpath -m "$2"); mkdir -p "$W"; cd "$W"
M="$R/research/2026-12-24-hazel-ratio-support"
python3 -B "$D/root_binding.py" "$R" "$D/safe-envelope-11-sym.json" > root-binding.json
cmp root-binding.json "$D/root-binding.json"
sha256sum -c "$D/candidate-chart.sha256"
python3 -B - <<'PY'
from pathlib import Path
N,W,D,T,Q=map(int,Path('candidate.chart').read_text().splitlines()[0].split())
Path('shape.mask').write_text(f'{N} 16\n'+('1'*16+'\n')*N)
Path('full.rows').write_text(f'0 {D}\n'*(2*N*N*W))
PY
g++ -O3 -std=c++17 "$M/outer.cpp" -o outer
g++ -O3 -std=c++17 "$M/independent.cpp" -o independent
g++ -O3 -std=c++17 "$M/ratio-filter.cpp" -o ratio-filter
g++ -O3 -std=c++17 "$M/ratio-audit.cpp" -o ratio-audit
./outer candidate.chart full.rows 16 shape.mask 3 0 sample.del > sample.json
python3 -B "$M/audit.py" candidate.chart shape.mask 16 sample.json --axes > axes.txt
./independent axes.txt sample.del full.rows 0 > sample.audit.json
./ratio-filter axes.txt full.rows ratio.witness > ratio.json
./ratio-audit axes.txt full.rows ratio.witness > ratio.audit.json
for p in sample.json sample.audit.json ratio.json ratio.audit.json; do cmp "$p" "$D/$p"; done
sha256sum -c "$D/support-witness.sha256"
echo "All fixed-chart exclusions independently checked; no interval claimed."
