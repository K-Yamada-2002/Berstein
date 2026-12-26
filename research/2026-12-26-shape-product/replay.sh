#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
source_dir="$PWD"
sha256sum -c SHA256SUMS
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
python3 -BS prepare-fixture.py "$work/short21123" | diff -u setup.json -
# Build the exact independent local replay. Search code not used at acceptance.
cp base-audit.cpp make_shape_audit.py shape_product_audit.cpp "$work/"
cd "$work"
python3 make_shape_audit.py
g++ -O3 -std=c++17 shape_product_audit.cpp -o "$work/audit"
base64 -d "$source_dir/fixture.bin.xz.b64" | xz -dc > "$work/fixture.bin"
echo '40b291543892655a0c939c568a692e8ca6f3dd827b7b0a09a78cbabce329700b  fixture.bin' | sha256sum -c -
HAZEL_GEOMETRY_MASK="$work/short21123/geometry" SHAPE_AXIS_MODE=1 "$work/audit" "$work/short21123/chart" "$work/short21123/empty.rows" "$work/fixture.bin" 0 > "$work/audit.log" 2> "$work/audit.err"
diff -u "$source_dir/fixture.audit.log" "$work/audit.log"
diff -u "$source_dir/fixture.audit.err" "$work/audit.err"
python3 - <<'PYNEG'
from pathlib import Path
import struct
x=Path("fixture.bin").read_bytes();h=list(struct.unpack_from("<10I",x));r,nt,nd=struct.unpack_from("<3I",x,40)
assert nt>0 and nd>0
h[-1]=1
Path("no-donors.bin").write_bytes(struct.pack("<10I",*h)+struct.pack("<3I",r,nt,0)+x[52:52+8*nt])
PYNEG
if HAZEL_GEOMETRY_MASK="$work/short21123/geometry" SHAPE_AXIS_MODE=1 "$work/audit" "$work/short21123/chart" "$work/short21123/empty.rows" "$work/no-donors.bin" 0; then
  echo 'ERROR: donorless positive block accepted'; exit 1
fi
if HAZEL_GEOMETRY_MASK="$work/short21123/geometry" SHAPE_AXIS_MODE=2 "$work/audit" "$work/short21123/chart" "$work/short21123/empty.rows" "$work/fixture.bin" 0; then
  echo 'ERROR: incompatible axis mode accepted'; exit 1
fi

python3 "$source_dir/audit_virtual_midpoint.py" "$work/short21123/chart" "$source_dir/fixture.bin.midpoint-sample" 4 16 1 | diff -u "$source_dir/midpoint-sample.json" -
python3 "$source_dir/core_hsp.py" "$work/fixture.bin" | diff -u "$source_dir/core.json" -
# Test independently checked root-reachable fine shape containment.
g++ -O3 -std=c++17 "$source_dir/shape_reach.cpp" -o "$work/shape"
"$work/shape" "$work/short21123/chart" "$work/short21123/seeds" 8192 64 "$work/shape64"
python3 "$source_dir/audit_shape.py" "$work/short21123/chart" "$work/short21123/seeds" "$work/shape64"
# Abstract OR core extractor controls.
g++ -O3 -std=c++17 "$source_dir/or_core.cpp" -o "$work/or"
python3 "$source_dir/audit_or.py" "$work/or"
echo 'Independent shape fixture, midpoint exclusions, and combinatorial controls passed.'
