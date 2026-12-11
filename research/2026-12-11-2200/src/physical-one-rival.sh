#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")/.." && pwd)
G="$D/local42/binary-fine"
mkdir -p "$D/local42/collars"
M=${1:-"$G/seed.bin"}
while IFS=$'\t' read -r lo hi root;do
  out="$D/local42/collars/${root//\//-}"
  mkdir -p "$out"
  env PREFER_BALANCE=1 MIN_DEMAND=1 python3 "$D/new/entry-collar.py" "$G/candidate.dat" "$G/candidate.json" "$root" "$lo" "$hi" 6 "$M" "$out/entry.json" no >"$out/find.json"
  if python3 -c 'import json,sys;assert json.load(open(sys.argv[1]))["total_physical_chain"]' "$out/find.json" 2>/dev/null;then
    node "$D/new/audit-entry-collar.mjs" "$G/candidate.dat" "$G/candidate.json" "$M" "$out/entry.json" "$lo" "$hi" "$root" >"$out/entry.audit.json"
  fi
done < <(jq -r '.window as [$a,$b] | .roots[] | [$a,$b,.root] | @tsv' "$D/local-receipts/one-rival-collars.jsonl")
