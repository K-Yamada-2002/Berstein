#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
base="$here/../2026-11-22-length4"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
node "$base/prepare.cjs" "$work/geometry"
printf '%s  %s\n' e04ef560bc3146c423ab55188ce318bf8167b3840eda1526fe8a8c6dcfa0006c "$work/geometry.dat" | sha256sum -c -
python3 -B -S "$base/unpack.py" "$base/adopted.bits.xz.b64" "$work/adopted.bin"
node "$here/verify-non4.cjs"
python3 -B -S "$here/verify-twofour.py" "$work/geometry.meta.json" "$work/adopted.bin" "$here/bridge.json"
