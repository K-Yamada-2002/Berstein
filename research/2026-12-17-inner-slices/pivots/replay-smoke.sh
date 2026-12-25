#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B periodic_pivots.py > "$tmp/pivots"
diff -u periodic.json "$tmp/pivots"
python3 -B annulus_entries.py > "$tmp/atlas"
diff -u annulus-entries.ndjson "$tmp/atlas"
python3 -B entry_gap.py > "$tmp/gap"
diff -u entry-gap.json "$tmp/gap"
python3 -B new_annulus.py 2e-7 "$tmp/w.tsv" --negative 4/12 --positive 3/12 > "$tmp/fixed.log"
python3 -B new_annulus.py --verify 2e-7 "$tmp/w.tsv" --negative 4/12 --positive 3/12 >> "$tmp/fixed.log"
diff -u fixed4.log "$tmp/fixed.log"
python3 -B audit_annulus.py "$tmp/w.tsv" fixed4.log 2e-7 4/12 3/12
# Retag one witness to the other sign; the standalone audit must reject.
sed '1s/^0/1/' "$tmp/w.tsv" > "$tmp/bad.tsv"
if python3 -B audit_annulus.py "$tmp/bad.tsv" fixed4.log 2e-7 4/12 3/12 > "$tmp/bad.log" 2>&1; then
    echo 'Retagged witness unexpectedly passed' >&2
    exit 1
fi
grep -q AssertionError "$tmp/bad.log"
