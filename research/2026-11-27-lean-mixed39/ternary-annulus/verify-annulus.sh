#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C LEAN_NUM_THREADS=1
here=$(cd -- "$(dirname -- "$0")" && pwd)
[[ $# == 1 || $# == 2 ]] || { echo 'usage: verify-annulus.sh BUILD_DIR [DATA_DIR]' >&2; exit 2; }
: "${MIXED_BUILD_DIR:?Set to the built #39/#42 overlay}"
: "${OUTWARD_BUILD_DIR:?Set to the built #52 overlay}"
: "${R7_WORKDIR:?Set to the pinned #40 build}"
: "${LEAN_PROJECT_ROOT:?Set to the pinned upstream project}"
mixed=$(realpath "$MIXED_BUILD_DIR")
outward=$(realpath "$OUTWARD_BUILD_DIR")
r7=$(realpath "$R7_WORKDIR")
project=$(realpath "$LEAN_PROJECT_ROOT")
mkdir -p "$1"
build=$(realpath "$1")
data=
if [[ $# == 2 ]]; then data=$(realpath "$2"); fi
if [[ -n ${LEAN_BIN_DIR:-} ]]; then export PATH="$LEAN_BIN_DIR:$PATH"; fi
cd "$project"
lean=$(lake env lean --print-prefix)/bin/lean
"$lean" --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
export LEAN_PATH="$build:$mixed:$outward:$r7/src:$r7/overlay:$(env -u LEAN_PATH lake env printenv LEAN_PATH)"
cd "$build"
cp "$here"/TernaryAnnulus*.lean .
mapfile -t guard < "$here/fixtures/guard-modules.txt"
for f in TernaryAnnulus{,Gain,Den,Glue,Expr,Bands,Ratio,Coeffs,Prefixes,Greedy,Limit,Automaton,Seeds,Context,Shape}    "${guard[@]}" TernaryAnnulus{Point,Wide,FiniteData,Finite,Labels,Bits,AtlasLabels,Words,Scaled,DenCore,ActualWords}; do
  "$lean" -DautoImplicit=false -o "$f.olean" "$f.lean"
done
if [[ -n $data ]]; then
  (cd "$data"; sha256sum -c "$here/length4-sha256.txt")
  "$lean" --run "$here/TernaryAnnulusBitsIO.lean" "$data/candidate.dat" "$data/adopted.bin"
  "$lean" --run "$here/TernaryAnnulusAtlasIO.lean" "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin"
fi
