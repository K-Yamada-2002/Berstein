#!/usr/bin/env bash
set -euo pipefail
P=$(cd "$(dirname "$0")" && pwd)
cd "$P/pinned"
a=research/2026-12-28-projective
b=research/2026-12-28-boundary-fibers
c=research/2026-12-29-diagonal
m=research/2026-12-28-double-430
r=research/2026-12-28-rational-dimension
python3 -BS "$a/replay.py"
python3 -BS "$a/planes.py"
python3 -BS "$b/check.py" | diff -u "$b/result.json" -
python3 -BS "$b/audit.py"
python3 -BS "$b/height.py"
python3 -BS "$m/arms.py" | diff -u "$m/arms.json" -
python3 -BS "$c/core.py" | diff -u "$c/core.json" -
python3 -BS "$c/threshold.py" | diff -u "$c/threshold.json" -
python3 -BS "$r/check_examples.py"
python3 -BS "$P/independent_graph.py" | diff -u "$P/independent_graph.log" -
python3 -BS "$P/independent_marked.py" | diff -u "$P/independent_marked.log" -
