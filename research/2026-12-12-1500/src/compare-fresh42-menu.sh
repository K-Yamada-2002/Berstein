#!/bin/bash
set -eu
D=$(cd "$(dirname "$0")" && pwd);A="$D/replay/research/2026-11-29-evening-palindrome/src"; label=$1;g=$2;b=$3;t=$4
cd "$D/fresh42/$label";mkdir -p wide
python3 "$A/add-balanced.py" atom wide/candidate 2 >wide/add-pairs.log
python3 "$D/audit-input-variable-balance.py" wide/candidate.dat wide/candidate.json >wide/atlas.json
ln -sf ../seed.bin wide/projected.bin
python3 "$D/probe-one.py" . "$g" "$b" "$t" seed.bin >wide/base-stock.json
python3 "$D/probe-one.py" wide "$g" "$b" "$t" seed.bin >wide/wide-stock.json
jq -c '{geometry,bin,type,stock}' wide/{base,wide}-stock.json
