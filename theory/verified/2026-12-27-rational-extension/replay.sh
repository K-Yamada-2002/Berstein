#!/bin/sh
set -eu
cd "$(dirname "$0")"
old=../../../research/2026-12-14-balanced-rational/pairs.txt.gz
python3 -BS check_combined.py below above compact-below compact-above "$old" | diff -u combined-audit.json -
echo 'PASS all 11,508 exact guarded returns'
