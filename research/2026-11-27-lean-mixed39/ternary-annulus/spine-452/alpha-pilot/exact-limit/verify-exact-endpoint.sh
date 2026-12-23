#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C LEAN_NUM_THREADS=1
here="$(cd -- "$(dirname -- "$0")" && pwd)"
test "$#" -eq 4
spectra="$(cd -- "$1" && pwd)"
open="$(cd -- "$2" && pwd)"
data="$(cd -- "$3" && pwd)"
mkdir -p "$4"
out="$(cd -- "$4" && pwd)"
export LEAN_PATH="$out:$open:$spectra:${LEAN_PATH:?Use the current #40 guard and proof overlay}"
lean --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
(cd "$data"; sha256sum -c "$here/../fixed-collar/right-length4.sha256")
cd "$out"
cp "$here/"{RightAlphaWindows,RightAlphaPeak,RightAlphaEndpoint,RightFullyJoined}.lean .
for m in RightAlphaWindows RightAlphaPeak RightAlphaEndpoint RightFullyJoined; do
  lean -DautoImplicit=false -o "$m.olean" "$m.lean"
done
lean --run "$spectra/RightFixedJoinedIO.lean" "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
lean --run "$open/RightAnnulusFullIO.lean" "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
