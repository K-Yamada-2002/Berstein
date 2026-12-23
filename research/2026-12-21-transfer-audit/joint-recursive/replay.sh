#!/usr/bin/env bash
set -euo pipefail
root=$PWD
d=$root/research/2026-12-21-transfer-audit/joint-recursive
work=${1:?new working directory required}
bash research/2026-12-21-transfer-audit/transported/replay.sh "$work" layers
work=$(cd "$work" && pwd)
cp "$d"/local/* "$work/local/"
cp "$d"/{joint.py,inverse_audit.py} "$work/"
cd "$work"
cc=${CXX:-c++}
export WIDE_RATIOS=1
mkdir -p receipts
$cc -O3 -std=c++17 local/dead.cpp -o local/dead
printf '55991 1 1 7 45 47\n' | local/dead inputs/short13/chart inputs/short13/rows 32 7 8 8 1 800000 48 180 dead.atoms 6
cmp dead.atoms.deleted "$d/receipts/dead.atoms.deleted"
$cc -O3 -std=c++17 local/dom.cpp -o local/dom
$cc -O3 -std=c++17 local/frozendom.cpp -o local/frozendom
printf '720 736\n' | local/dom inputs/short13/chart inputs/short13/rows 32 7 400000 120 dead.atoms.deleted 1
mv recursive-dom-success.tsv receipts/dom7.tsv
printf '720 736\n' | local/frozendom inputs/short13/chart inputs/short13/rows 32 7 dead.atoms.deleted 1 receipts/dom7.tsv
printf '724 725\n' | local/dom inputs/short13/chart inputs/short13/rows 32 11 1500000 100 dead.atoms.deleted 1
mv recursive-dom-success.tsv receipts/dom11-724.tsv
printf '724 725\n' | local/frozendom inputs/short13/chart inputs/short13/rows 32 11 dead.atoms.deleted 1 receipts/dom11-724.tsv
$cc -O3 -std=c++17 local/hub.cpp -o local/hub
$cc -O3 -std=c++17 local/frozenhub.cpp -o local/frozenhub
printf '724 725\n' | local/hub inputs/short13/chart inputs/short13/rows 128 11 1500000 90 dead.atoms.deleted 1
mv hub-success.tsv receipts/hub11.tsv
printf '724 725\n' | local/frozenhub inputs/short13/chart inputs/short13/rows 128 11 dead.atoms.deleted 1 receipts/hub11.tsv
sha256sum -c "$d/frozen-tables.sha256"
python3 inverse_audit.py
awk '$10!=7' receipts/dom7.tsv > missing-root.tsv
if printf '720 736\n' | local/frozendom inputs/short13/chart inputs/short13/rows 32 7 dead.atoms.deleted 1 missing-root.tsv > mutation-root.log 2>&1; then exit 3; fi
grep -q 'missing root' mutation-root.log
awk '$10>1' receipts/dom11-724.tsv > missing-leaves.tsv
if printf '724 725\n' | local/frozendom inputs/short13/chart inputs/short13/rows 32 11 dead.atoms.deleted 1 missing-leaves.tsv > mutation-leaves.log 2>&1; then exit 3; fi
grep -q 'uncovered frozen_set row' mutation-leaves.log
