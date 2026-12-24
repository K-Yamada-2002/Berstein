#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
dyn=${DYN_DIR:-../2026-12-24-dynamic-band}
fast=${FAST_DIR:-../2026-12-24-band-fast-control}
python3 -B "$dyn/band_projection.py" x-post-3-.04.graph x-dynamic-local-1-7.band.proof dynamic-positive.projection.json | diff -u dynamic-positive.audit.jsonl -
python3 -B "$dyn/band_projection.py" x-post-3-.04.graph x-dynamic-tight-local.band.proof tight-positive.projection.json | diff -u tight-positive.audit.jsonl -
python3 -B compare_child_cells.py x-post-3-.04.graph x-dynamic-local-1-7.band.proof x-dynamic-tight-local.band.proof | diff -u dependency-counts.json -
python3 -B "$fast/band_exact.py" toy.graph toy-band-tight.core.rect toy-band-tight.core.band.proof --affine-toy | diff -u toy-band-tight.audit.json -
