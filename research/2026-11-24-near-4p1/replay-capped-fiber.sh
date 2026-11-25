#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
python3 -B robust-fiber.py
python3 -B collar-gaps.py
python3 -B pressure-cycle.py
python3 -B binary-pressure.py
python3 -B cap-projection.py "$work/caps.json"
node matched-chart.mjs necessary-complete.json empty 1500 "$work/chart.json"
node verify-caps.mjs "$work/chart.json" "$work/caps.json"
node verify-robust-fiber.mjs "$work/chart.json"
python3 -B longer-ban-certificate.py
python3 -B exclude-splice.py
node verify-exclude-splice.mjs "$work/chart.json"
