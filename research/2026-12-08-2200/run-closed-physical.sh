#!/bin/bash
set -euo pipefail
d=$(cd "$(dirname "$0")"&&pwd)
r="$d/receipts";main=$(realpath "$1");out=$2
[[ ! -e "$out" ]];mkdir -p "$out";out=$(realpath "$out")
AUDIT_WORKDIR="$out" bash "$main/research/2026-12-08-r7-prefix18-closed/verify.sh" --prepare-only > "$out/prep.log"
cd "$out"
node "$main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json adopted.bin "$r/one-closed-physical-row.json" 4373454987/1000000000 437347324127/100000000000 11133/12132 > one-closed-physical-row.audit.json
cmp one-closed-physical-row.audit.json "$r/one-closed-physical-row.audit.json"
node "$main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json adopted.bin "$r/closed-physical-chain.json" 2186616247527695475765921/500000000000000000000000 437347324127/100000000000 11133/12132 > closed-physical-chain.audit.json
cmp closed-physical-chain.audit.json "$r/closed-physical-chain.audit.json"
python3 "$d/src/critical-necessary-windows.py" marked-input.json > critical-necessary-windows.jsonl
cmp critical-necessary-windows.jsonl "$r/critical-necessary-windows.jsonl"
node "$d/src/audit-right-reinsertion.mjs" marked-input.json > right-reinsertion.audit.json
cmp right-reinsertion.audit.json "$r/right-reinsertion.audit.json"
cat one-closed-physical-row.audit.json right-reinsertion.audit.json
