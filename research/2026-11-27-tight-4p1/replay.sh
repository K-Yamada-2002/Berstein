#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
for mode in physical first normalized; do
  node --max-old-space-size=1900 "$here/discover.cjs" "$mode" > "tighter-$mode.txt"
done
sha256sum -c "$here/SHA256SUMS"
node "$here/verify.cjs" . tighter both > actual.jsonl
cmp actual.jsonl "$here/verification.jsonl"
cat actual.jsonl
