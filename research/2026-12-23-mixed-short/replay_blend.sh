#!/usr/bin/env bash
set -euo pipefail
d=research/2026-12-23-mixed-short
python3 -B -S "$d/independent.py" | diff -u "$d/independent.json" -
