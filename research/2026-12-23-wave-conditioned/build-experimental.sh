#!/bin/sh
# From repository root; create disposable source and binaries only.
set -eu
d=research/2026-12-23-wave-conditioned
p=research/2026-12-20-width
w=${1:-$(mktemp -d)}
mkdir -p "$w"
cp "$p/verify.cpp" "$w/verify.cpp"
patch -s "$w/verify.cpp" -o "$w/verify_conditioned.cpp" <"$d/verify.patch"
patch -s "$w/verify_conditioned.cpp" -o "$w/verify_conditioned_span.cpp" <"$d/span.patch"
patch -s "$w/verify_conditioned_span.cpp" -o "$w/verify_tight.cpp" <"$d/cross-ratio.patch"
patch -s "$w/verify_tight.cpp" -o "$w/verify_shape.cpp" <"$d/shape.patch"
patch -s "$w/verify_shape.cpp" -o "$w/verify_shape_adaptive.cpp" <"$d/shape-adaptive.patch"
patch -s "$w/verify_tight.cpp" -o "$w/verify_hub_capture.cpp" <"$d/capture.patch"
patch -s "$w/verify_hub_capture.cpp" -o "$w/verify_shape_capture.cpp" <"$d/capture-shape.patch"
patch -s "$w/verify_shape_capture.cpp" -o "$w/verify_shape_capture_adaptive.cpp" <"$d/capture-shape-adaptive.patch"
c++ -O3 -std=c++17 "$w/verify_shape_adaptive.cpp" -o "$w/verify_shape_adaptive"
patch -s "$w/verify_shape_adaptive.cpp" -o "$w/verify_shape_hub.cpp" <"$d/verify-hub.patch"
c++ -O3 -std=c++17 "$w/verify_shape_hub.cpp" -o "$w/verify_shape_hub"
# Capture version limits each arm to <=8 appended digits and supports
# total moves up to 16 in the repair driver. Export must still be replayed.
c++ -O3 -std=c++17 -DMAXD=256 -I "$w" "$d/repair_batch.cpp" -o "$w/repair_batch"
c++ -O3 -std=c++17 -DCONDITIONED -I "$w" "$d/probe_shape_adaptive.cpp" -o "$w/probe_shape_adaptive"
cp "$p/search/discover.cpp" "$w/discover.cpp"
patch -s "$w/discover.cpp" -o "$w/discover_conditioned.cpp" <"$d/search.patch"
patch -s "$w/discover_conditioned.cpp" -o "$w/discover_conditioned_fast.cpp" <"$d/search-fast.patch"
patch -s "$w/discover_conditioned_fast.cpp" -o "$w/discover_shape.cpp" <"$d/search-shape.patch"
patch -s "$w/discover.cpp" -o "$w/hub.cpp" <"$d/hub.patch"
patch -s "$w/hub.cpp" -o "$w/hub_opt.cpp" <"$d/hub-opt.patch"
c++ -O3 -std=c++20 "$w/discover_shape.cpp" -o "$w/discover_shape"
c++ -O3 -std=c++20 "$w/hub_opt.cpp" -o "$w/hub_opt"
patch -s "$w/verify_shape_adaptive.cpp" -o "$w/verify_variant.cpp" <"$d/verify-variant.patch"
patch -s "$w/verify_shape_capture_adaptive.cpp" -o "$w/verify_variant_capture.cpp" <"$d/capture-variant.patch"
patch -s "$w/discover_conditioned_fast.cpp" -o "$w/discover_variant.cpp" <"$d/search-variant.patch"
c++ -O3 -std=c++17 "$w/verify_variant.cpp" -o "$w/verify_variant"
c++ -O3 -std=c++17 -DMAXD=256 -I "$w" "$d/repair_batch_variant.cpp" -o "$w/repair_batch_variant"
c++ -O3 -std=c++17 -DCONDITIONED -I "$w" "$d/probe_variant.cpp" -o "$w/probe_variant"
c++ -O3 -std=c++20 "$w/discover_variant.cpp" -o "$w/discover_variant"
patch -s "$w/discover_conditioned_fast.cpp" -o "$w/mixed.cpp" <"$d/search-mixed.patch"
patch -s "$w/discover_conditioned.cpp" -o "$w/hub_conditioned.cpp" <"$d/hub-conditioned.patch"
c++ -O3 -std=c++20 "$w/mixed.cpp" -o "$w/mixed"
c++ -O3 -std=c++20 "$w/hub_conditioned.cpp" -o "$w/hub_conditioned"
c++ -O3 -std=c++20 "$w/discover_conditioned_fast.cpp" -o "$w/discover_conditioned_fast"
