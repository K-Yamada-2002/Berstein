#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")/.." && pwd);cd "$D"
label=$1;floor=$2;word=$3;budget=$4
case "$label" in rare-predecessor|rare-shorter-predecessor);;*)exit 2;;esac
c="$D/charts/$label"
TIMEFORMAT='real %R user %U sys %S'
{ time bash prepare-chart.sh "$label" "$floor" "$word"; } >"local-receipts/$label.prepare" 2>"local-receipts/$label.prepare.time"
B=1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,131212121311131212
python3 envelope.py "$B,$word" 11133/12132 110 >"$c/marked-input.json"
node audit-marked-general.mjs "$c/marked-input.json" >"$c/marked-cap.json"
python3 - "$floor" "$c/marked-cap.json" <<'PY'
from fractions import Fraction as F
import sys,json
j=json.load(open(sys.argv[2]));assert j['passed'] and F(j['exact_range'][1])<F(sys.argv[1])
PY
# The matched target is the original exact floor, not the less ambitious
# decimal used in any other chart. Stock physical verification is mandatory.
test -s "$c/start.demand" && test -s "$c/entry-5.audit.json"
bash run-scope.sh "$label" "$budget"
