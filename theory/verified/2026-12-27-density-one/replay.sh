#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -BS check_original.py --single | diff -u original-single.json -
python3 -BS check_single.py | diff -u independent-single.json -
python3 -BS check_all_guards.py | diff -u independent-all.json -
