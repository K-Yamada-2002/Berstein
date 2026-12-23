#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C LEAN_NUM_THREADS=1
here="$(cd -- "$(dirname -- "$0")" && pwd)"
test "$#" -eq 2
data="$(cd -- "$1" && pwd)"
mkdir -p "$2"
build="$(cd -- "$2" && pwd)"
export LEAN_PATH="$build:${LEAN_PATH:?Use the 4.32.1 #40 overlay, including the built rational B19 entry}"
lean --version | grep -F f054605aea4b840552cca2e725580bffd1e1b704
(cd "$data"; sha256sum -c "$here/data.sha256"; sha256sum -c "$here/atlas.sha256")
cd "$build"
cp "$here/"B19{SharpBase,SharpValue,SharpArmsGen,SharpUpperGen,SharpReject,GuardInputs,Exact,Release,KernelGreedy}.lean .
python3 -B "$here/propose-sharp.py" .
cmp B19SharpBulk.lean "$here/B19SharpBulk.lean"
cmp B19PointedData.lean "$here/B19PointedData.lean"
node "$here/independent-pointed.mjs" B19PointedData.lean B19SharpBulk.lean
for m in B19SharpBase B19SharpArmsGen B19SharpValue B19SharpBulk B19SharpReject B19SharpUpperGen B19GuardInputs B19PointedData B19Exact B19Release B19KernelGreedy; do
  echo "building $m"
  lean -DautoImplicit=false -o "$m.olean" "$m.lean"
done
lean --run "$here/B19ExactIO.lean" "$data/candidate.dat" "$data/atlas.dat" "$data/adopted.bin" full
