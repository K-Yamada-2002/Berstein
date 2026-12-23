#!/bin/sh
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$HERE/../.." && pwd)
cd "$ROOT"
MODE=${1:-full}
case "$MODE" in
    full|--light) ;;
    *) echo "usage: sh $0 [--light]" >&2; exit 2 ;;
esac
printf 'Repository: '; git rev-parse HEAD
# The input program and certificate must be from PR #106's pinned
# head 4b16f1e5327b89052453dd2f50f82b3b879ad1e4 or its integrated copy.
python3 -B -S "$HERE/audit-chart-entry.py"
python3 -B -S "$HERE/audit-table-input.py"
python3 -B -S research/2026-12-23-guard/audit.py
# An actual regenerated residual is archived here. This script also
# calls the independently implemented geometry audit, so do not repeat it.
if [ -f "$HERE/rank-residual.txt.xz" ]; then
    python3 -B -S "$HERE/audit-rank-residual.py"
else
    python3 -B -S "$HERE/audit-period-geometry.py"
fi
# Separate experimental thirteen-ban guard; not an interval proof.
python3 -B -S "$HERE/audit-hazel-13.py"
[ "$MODE" = "--light" ] && exit 0
# Reproduce and compare all original fixed-table and rank checks.
t=$(mktemp)
trap 'rm -f "$t"' EXIT
python3 -B -S research/2026-12-23-guard/verify_guard.py > "$t"
diff -u research/2026-12-23-guard/verification.json "$t"
PYTHONPATH=research/2026-12-20-width python3 -B -S - <<'PY'
from tempfile import TemporaryDirectory
from pathlib import Path
import departure as base,json
with TemporaryDirectory() as d:
    cfg,c,bind,chart,rows=base.data(Path(d))
    print(json.dumps(base.windows(c,cfg,bind),indent=2))
PY
