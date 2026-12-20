#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
python3 -B -S "$here/exclude_wave_seam.py" | diff -u "$here/wave-exclusion.json" -
python3 -B -S "$here/wave_seam_endpoints.py" | diff -u "$here/wave-seam-endpoints.json" -
python3 -B -S "$here/wave_seam_witness.py" | diff -u "$here/wave-seam-witness.json" -
node "$here/independent_wave_seam.mjs" | diff -u "$here/wave-seam-independent.json" -
