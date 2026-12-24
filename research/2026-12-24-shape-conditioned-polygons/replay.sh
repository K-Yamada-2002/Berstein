#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python adaptive_local_audit.py
python shape_conditioned_audit.py --K 4 --depth 2
python shape_conditioned_audit.py --K 8 --depth 4
python shape_checker_local_audit.py
python independent_conditioned_audit.py --K 1 --depth 1
python independent_conditioned_audit.py --K 4 --depth 2
python independent_conditioned_audit.py --K 8 --depth 4
python hull_adapt_check.py toy/toy.graph toy/toy-refined.adaptive.closed toy/toy-refined.proof --affine-toy
python shape_hull_check.py toy/toy.graph toy/toy-shape.closed toy/toy-refined.proof --affine-toy
python shape_hull_check.py toy/toy2.graph toy/toy2.shape.closed toy/toy2.proof --affine-toy
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
if python hull_adapt_check.py toy/toy.graph toy/toy-refined-bad.adaptive.closed toy/toy-refined-bad.proof --affine-toy >"$tmp" 2>&1; then
 echo "mutation unexpectedly accepted";exit 1
fi
grep -q 'missing adaptive child' "$tmp"
printf '%s\n' 'adaptive mutation: rejected'
if python shape_hull_check.py toy/toy2.graph toy/toy2-bad.shape.closed toy/toy2-bad.proof --affine-toy >"$tmp" 2>&1; then
 echo "conditioned mutation unexpectedly accepted";exit 1
fi
grep -q 'missing conditioned child' "$tmp"
printf '%s\n' 'conditioned mutation: rejected'
