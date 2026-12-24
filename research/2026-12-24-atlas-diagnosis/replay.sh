#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd);R=$(realpath "$1");O=$(realpath -m "$2");mkdir -p "$O";cd "$O"
cp "$D/source/"*.py "$D/source/"*.cpp .
P="$D/inputs";E="$D/receipts";W="$R/research/2026-12-20-width"
xz -dc "$P/matched.rows.xz" > matched.rows
python3 -B make_mask.py "$P/chart" "$P/root-binding.json" 16 6 16 16 support.mask > S16.json
cmp support.mask "$P/S16.mask";cmp S16.json "$E/S16.json"
python3 -B audit_mask.py "$P/chart" support.mask "$P/root-binding.json" 6 16 16 > S16.audit.json;cmp S16.audit.json "$E/S16.audit.json"
python3 -B make_conditional.py "$W/verify.cpp" conditional.cpp
python3 -B make_variants.py
g++ -O3 -std=c++17 probe_conditional.cpp -o probe_conditional
g++ -O3 -std=c++17 probe_allpairs.cpp -o probe_allpairs
g++ -O3 -std=c++17 probe_witness.cpp -o probe_witness
./probe_conditional "$P/chart" matched.rows 16 8 < "$P/targets" > plain.log;cmp plain.log "$E/plain.log"
./probe_conditional "$P/chart" matched.rows 16 8 support.mask < "$P/targets" > support.log;cmp support.log "$E/support.log"
./probe_allpairs "$P/chart" matched.rows 16 8 < "$P/targets" > allpairs-plain.log;cmp allpairs-plain.log "$E/allpairs-plain.log"
./probe_allpairs "$P/chart" matched.rows 16 8 support.mask < "$P/targets" > allpairs-support.log;cmp allpairs-support.log "$E/allpairs-support.log"
./probe_witness "$P/chart" matched.rows 16 8 support.mask < "$P/targets" > witnesses.txt;cmp witnesses.txt "$E/witnesses.txt"
python3 -B full_tail.py "$P/chart" witnesses.txt 36 > full_tail.jsonl;cmp full_tail.jsonl "$E/full_tail.jsonl"
python3 -B audit_full_tail.py "$P/chart" full_tail.jsonl > audit.json;cmp audit.json "$E/audit.json"
python3 -B past.py "$P/chart" "$P/root-binding.json" 16 16 full_tail.jsonl > past.jsonl;cmp past.jsonl "$E/past.jsonl"
python3 -B audit_past.py "$P/chart" "$P/root-binding.json" past.jsonl 16 16 > past.audit.json;cmp past.audit.json "$E/past.audit.json"
python3 -B make_atlas.py "$P/chart" "$P/root-binding.json" full_tail.jsonl 7 16 16 16 y6.atlas > y6.json;cmp y6.atlas "$E/y6.atlas";cmp y6.json "$E/y6.json"
python3 -B audit_atlas.py "$P/chart" y6.atlas "$P/root-binding.json" 7 16 16 > y6.audit.json;cmp y6.audit.json "$E/y6.audit.json"
python3 -B make_verifier.py "$W/verify.cpp" verify-atlas.cpp
g++ -O3 -std=c++17 probe_atlas.cpp -o probe_atlas
g++ -O3 -std=c++17 verify-atlas.cpp -o verify_atlas
./probe_atlas "$P/chart" matched.rows y6.atlas 8 < "$P/targets" > probe.log;cmp probe.log "$E/probe.log"
for K in 3 4; do
 python3 -B make_all_gaps.py "$P/chart" "$P/root-binding.json" full_tail.jsonl "$K" 8 16 16 "y6-all-K${K}.atlas" > "y6-all-K${K}.json"
 cmp "y6-all-K${K}.atlas" "$E/y6-all-K${K}.atlas";cmp "y6-all-K${K}.json" "$E/y6-all-K${K}.json"
 python3 -B audit_atlas.py "$P/chart" "y6-all-K${K}.atlas" "$P/root-binding.json" "$K" 16 16 > "y6-all-K${K}.audit.json";cmp "y6-all-K${K}.audit.json" "$E/y6-all-K${K}.audit.json"
 ./probe_atlas "$P/chart" matched.rows "y6-all-K${K}.atlas" 8 < "$P/targets" > "probe-all-K${K}.log";cmp "probe-all-K${K}.log" "$E/probe-all-K${K}.log"
done
P0="$D/petal"
python3 -B make_atlas.py "$P0/chart" "$P0/root.json" "$P0/empty.jsonl" 5 16 3 4 petal.atlas > petal.atlas.json;cmp petal.atlas "$P0/atlas";cmp petal.atlas.json "$P0/atlas.json"
python3 -B audit_atlas.py "$P0/chart" petal.atlas "$P0/root.json" 5 3 4 > petal.atlas.audit.json;cmp petal.atlas.audit.json "$P0/atlas.audit.json"
xz -dc "$W/petal.txt.xz" > petal.rows
./verify_atlas "$P0/chart" petal.rows petal.atlas 5 > petal.verify-atlas.json;cmp petal.verify-atlas.json "$P0/verify-atlas.json"
g++ -O3 -std=c++17 "$W/verify.cpp" -o original
./original "$P0/chart" petal.rows 16 5 > petal.verify-original.json;cmp petal.verify-original.json "$P0/verify-original.json"
