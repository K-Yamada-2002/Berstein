#!/usr/bin/env bash
set -eu
[[ -f shape-audit.cpp && -f shape-filter-audit.cpp ]]
for s in shape-audit shape-filter-audit; do
  sed 's/(12-level+x)/(24-level+x)/;s/depth<=12/depth<=24/' "$s.cpp" >"$s-depth24.cpp"
  c++ -O3 -std=c++17 "$s-depth24.cpp" -o "$s-depth24"
done
