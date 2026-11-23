#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "${1:-$here/../..}" && pwd)
old="$repo/upstream/Markov_interior/old"
p="$repo/research/2026-11-22-length4"
python3 -B -S "$repo/scripts/check_upstream.py"
(cd "$here" && sha256sum -c scripts.sha256)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
node "$p/prepare.cjs" "$work/geometry"
python3 -B -S "$p/unpack.py" "$p/adopted.bits.xz.b64" "$work/adopted.bin"
(cd "$work" && sha256sum -c "$here/prepared-inputs.sha256")
(cd "$old/certificates" && sha256sum -c "$here/upstream-inputs.sha256")
python3 -B -S "$here/check_old_rows.py" "$old/certificates"
node "$here/positive-attachment.mjs"
node "$here/length4-bridge.mjs" "$work/geometry.meta.json" "$work/adopted.bin"
node "$here/fixed-prefix-bridge.mjs" "$work/geometry.meta.json" "$work/adopted.bin"
node "$here/exact-annulus.mjs" "$work/geometry.meta.json" "$work/adopted.bin"
node "$here/outer.mjs"
node "$here/earlier-maximal-gap.mjs"
node "$here/maximal-gap.mjs"
