#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
old="$repo/research/2026-11-29-evening-palindrome"
mode=${1:-}
case "$mode" in
  "") bash "$old/verify.sh" ;;
  --reuse-verified-closure) bash "$old/verify.sh" --local-only
       echo 'Using the already recorded exact #44 successor-closure result on these same bytes.' ;;
  *) echo "Usage: verify.sh [--reuse-verified-closure]" >&2; exit 2 ;;
esac
work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT
cd "$work"
BANS=1313,21312,311131213,312131113,3131,131212131
src="$old/src"
python3 -B "$src/generate-selective.py" base "$BANS" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 >generation.log
python3 -B "$src/bands-atomic.py" base atom
python3 -B "$src/add-balanced.py" atom candidate 3/2
cat "$old"/adopted.bits.xz.b64.part-* > adopted.b64
python3 -B "$src/pack.py" unpack adopted.b64 adopted.bin fa8261bc0b8f3a305010db584f4acea02e12716bbc811fd9fb264985a837a63f
sha256sum -c "$old/frozen-pins.log"
node "$src/audit-root-families.mjs" candidate.dat candidate.json adopted.bin "$here/physical-chain.json" 87473535761/20000000000 437373/100000 111321/121331
python3 -B "$here/guard_exact.py"
python3 -B "$src/guard-finite.py" "$BANS" 32 218683839403/50000000000 111321/121331
echo 'Verified exact lower reach (3605320 - 13996 sqrt(10))/814203 with the pinned #44 closed family.'
