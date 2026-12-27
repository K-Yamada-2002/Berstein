#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -BS check_independent.py | diff -u independent.json -
python3 -BS check_pressure.py | diff -u independent-pressure.json -
for s in interpolate turns synchronize periodic; do python3 -BS original/$s/check.py | diff -u original/$s/results.json -; done
