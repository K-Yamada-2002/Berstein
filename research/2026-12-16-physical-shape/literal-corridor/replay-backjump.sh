#!/usr/bin/env bash
# Run from anywhere with Python 3.10+. Large temporary certificates are not tracked.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp "$here"/{corridor,literal_descent,verify_cert,audit_nested,reuse_tree,slice0,target-first,branch-deficits,backjump,lift-all,split-deficits,residual-lift,audit_backjump,audit-lifted9,flatten9,handoff-screen,try-transplant,audit-level,balanced-lift,audit-balanced,range-screen,flatten-balanced,immediate-no-both,tighter-patch}.py "$tmp"
cp "$here"/{segmented8,segmented-five8,ridge,five}.json "$tmp"
cd "$tmp"
unset CORRIDOR_BANS
python3 -B target-first.py segmented8.json 2 4 1 8000 look2.json > look2.log
python3 -B branch-deficits.py look2.json deficits.json > deficits.log
python3 -B audit_backjump.py segmented8.json gap deficits.json
python3 -B audit_backjump.py segmented8.json look look2.json
python3 -B backjump.py segmented8.json deficits.json 3 2300 backjump3.json > jump.log
python3 -B audit_backjump.py segmented8.json jump backjump3.json deficits.json
python3 -B lift-all.py segmented8.json 1 2 4 1 5500 lifted9.json > lift.log
python3 -B residual-lift.py segmented8.json lifted9.json 3500 4 residual9.json
python3 -B audit-lifted9.py segmented8.json lifted9.json residual9.json
python3 -B flatten9.py segmented8.json flattened-residual9.json lifted9.json residual9.json
python3 -B handoff-screen.py flattened-residual9.json
python3 -B try-transplant.py flattened-residual9.json transplants-all.json --all
python3 -B audit-level.py transplant flattened-residual9.json transplants-all.json
(
 export CORRIDOR_BANS="$tmp/five.json"
 python3 -B lift-all.py segmented-five8.json 1 2 4 1 5500 five-lift9.json > five-lift.log
 python3 -B residual-lift.py segmented-five8.json five-lift9.json 3500 4 five-residual9.json
 python3 -B audit-lifted9.py segmented-five8.json five-lift9.json five-residual9.json
)
python3 -B range-screen.py flattened-residual9.json
python3 -B balanced-lift.py flattened-residual9.json 3000 both balanced-full.json > balanced-full.log
python3 -B audit-balanced.py flattened-residual9.json balanced-full.json --full
python3 -B immediate-no-both.py balanced-full.json
python3 -B balanced-lift.py flattened-residual9.json 3000 unconstrained balanced-all-any.json > balanced-all-any.log
python3 -B audit-balanced.py flattened-residual9.json balanced-all-any.json --full
python3 -B flatten-balanced.py flattened-residual9.json balanced-all-any.json flattened-balanced9.json
python3 -B handoff-screen.py flattened-balanced9.json
python3 -B try-transplant.py flattened-balanced9.json balanced-transplants.json --all --balanced
python3 -B audit-level.py transplant flattened-balanced9.json balanced-transplants.json
sha256sum -c "$here/backjump.sha256"
if [ "${1:-}" = --ten ]; then
 python3 -B lift-all.py flattened-residual9.json 1 2 4 1 1800 lifted10.json > lift10.log
 python3 -B audit-level.py level flattened-residual9.json lifted10.json
 echo "cb9c41e0dc38474be3db007ecbf17e034ec6b6622178583c2fdf2dd370431de4  lifted10.json" | sha256sum -c
fi
if [ "${1:-}" = --tight ]; then
 sed 's/P=Q(509,500)\*\*155/P=Q(509,500)**75/' balanced-lift.py > balanced-75.py
 sed 's/P=Q(509,500)\*\*155/P=Q(509,500)**75/' audit-balanced.py > audit-tight75.py
 python3 -B balanced-75.py flattened-residual9.json 5000 unconstrained bound75-all.json > tight75.log
 python3 -B tighter-patch.py flattened-residual9.json bound75-all.json bound75-repaired.json
 python3 -B audit-tight75.py flattened-residual9.json bound75-repaired.json --full
 echo "48de42c9dde532696f2304167f6c32145aa5111d3fafda7f30a38718111a70a2  bound75-repaired.json" | sha256sum -c
fi
