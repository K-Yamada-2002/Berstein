#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -B band_exact.py toy.graph toy-band-fast.rect toy-band-fast.band.proof --affine-toy | diff -u toy-band-fast.audit.json -
if python3 -B band_exact.py toy.graph toy-band-fast.rect toy-band-fast.bad.proof --affine-toy >/dev/null 2>&1; then
 echo 'ERROR: missing donor interval accepted' >&2;exit 1
fi
