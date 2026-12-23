#!/usr/bin/env bash
set -euo pipefail
d=research/2026-12-23-mixed-short
python3 -B -S "$d/universal_analytic.py" | diff -u "$d/universal_analytic.txt" -
python3 -B -S "$d/universal.py" | diff -u "$d/universal.json" -
python3 -B -S "$d/bridge_audit.py" | diff -u "$d/bridge_audit.json" -
python3 -B -S "$d/subset_audit.py" | diff -u "$d/subset_audit.json" -
python3 -B -S "$d/subset_cap.py" | diff -u "$d/subset_cap.json" -
# Equal worst bounds may have many witness suffixes, and set iteration order
# is unspecified. Compare the exact bound, not the arbitrary tied suffix.
normalize_third() { awk '/^(A|B) [0-9]+ / {print $1,$2,$3,$4;next} /^(A|B|universal)/ {print}'; }
python3 -B -S "$d/third_thickness_audit.py" | normalize_third | diff -u <(normalize_third < "$d/third_thickness_audit.log") -
