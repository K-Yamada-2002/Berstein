#!/bin/bash
# Run outside the source directory, giving a fresh output directory.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd); O=$1
mkdir -p "$O";cd "$O"
python3 "$D/binary-central-gap.py" 4.18 4.185 4.19 4.195 4.1975 4.2 4.2025 4.205 4.21 4.215 4.22 4.225 4.23 4.235 4.24 4.245 4.25 >binary-targets.jsonl
node "$D/audit-binary-windows.mjs" >binary-windows.audit.jsonl
python3 "$D/one-rival-collars.py" 7 4.18 4.185 4.195 4.2 4.2025 4.205 4.21 4.215 4.235 >one-rival-collars.jsonl
node "$D/audit-one-rival.mjs" one-rival-collars.jsonl >one-rival-collars.audit.jsonl
node "$D/one-rival-point-net.mjs" one-rival-collars.jsonl >one-rival-point-net.jsonl
python3 "$D/audit-one-rival-point-net.py" one-rival-collars.jsonl one-rival-point-net.jsonl >one-rival-point-net.audit.jsonl
python3 "$D/short131-bulk-cap.py" >only131.greedy-cap.json
node "$D/audit-short131-bulk.mjs" >only131.greedy-cap.audit.json
sha256sum ./*.json ./*.jsonl
