#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; source="$here/source"; rec="$here/receipts"
repo="$1"; mode="${2:-}"
first="$repo/research/2026-12-29-first-physical-return"; d="$first/data"
w="$(mktemp -d)"; trap 'rm -rf "$w"' EXIT
(cd "$here"; sha256sum -c SHA256SUMS >/dev/null)
(cd "$first"; sha256sum -c SHA256SUMS >/dev/null)
python3 -BS "$source/height_input.py" "$d/four-16-1.5-64.json" "$d/actual-guarded.json" 1/1000000000000 >"$w/root.in" 2>"$w/height-domain.txt"
cmp "$w/root.in" "$rec/root.in";cmp "$w/height-domain.txt" "$rec/height-domain.txt"
python3 -BS "$source/audit_union.py" "$d/four-16-1.5-64.json" "$d/four-fast6-at22-23.mask" "$d/actual-guarded.json" "$rec/height-domain.txt" "$rec/union11.json" |cmp "$rec/audit11.txt" -
if python3 -BS "$source/audit_union.py" "$d/four-16-1.5-64.json" "$d/four-fast6-at22-23.mask" "$d/actual-guarded.json" "$rec/height-domain.txt" "$rec/mutation.json" >"$w/mutation" 2>&1; then
 echo 'Negative control unexpectedly accepted' >&2; exit 1
fi
mkdir "$w/old"; tar -xzf "$repo/research/2026-12-29-old-chart-local-diagnostic/exact-replay.tar.gz" -C "$w/old"
old="$w/old"; (cd "$old"; sha256sum -c SHA256SUMS >/dev/null)
cfg="$old/data/old-f4-fine.json"; mask="$old/checkpoints/lost-root-donor.mask"; entr="$old/receipts/old-entries-audit.json"; hull="$old/data/old-f4-hull.txt"
python3 -BS "$source/old_height.py" "$cfg" "$mask" "$entr" 6 "$hull" "$w/old-domain" >"$w/old-spans" 2>"$w/old-height.log"
cmp "$w/old-domain" "$rec/old-height-domain.txt"; cmp "$w/old-spans" "$rec/old-spans.txt"
python3 -BS "$source/select.py" "$w/old-domain" "$w/old-spans" 4 |cmp "$rec/old-union.json" -
python3 -BS "$source/old_audit.py" "$cfg" "$mask" "$entr" 4 "$hull" "$rec/old-union.json" >"$w/old-audit.log"
# old-audit.log in this release contains only depths 2,3,4.
cmp "$w/old-audit.log" "$rec/old-audit.log"
python3 -BS "$source/old_path_audit.py" "$cfg" "$mask" "$entr" 5 "$hull" "$rec/old-multistep.json" "$rec/old-lookahead-complete.json" |cmp "$rec/old-path-audit.log" -
python3 -BS "$source/old_cycle_screen.py" "$cfg" "$mask" "$entr" 5 "$hull" "$rec/old-multistep.json" >"$w/cycle.json"
cmp "$w/cycle.json" "$rec/old-cycle-screen.json"
python3 -BS "$source/old_cycle_audit.py" "$cfg" "$mask" "$entr" 5 "$hull" "$rec/old-cycle-screen.json" |cmp "$rec/old-cycle-audit.log" -
python3 -BS "$source/old_scc_audit.py" "$cfg" "$mask" "$entr" 5 "$hull" "$rec/old-scc.json" "$rec/old-multistep.json" "$rec/old-lookahead-complete.json" |cmp "$rec/old-scc-audit.log" -
if [[ "$mode" == "--full" || "$mode" == "--index" ]]; then
 g++ -O3 -std=c++17 "$source/height_index.cpp" -lgmpxx -lgmp -o "$w/index"
 "$w/index" "$d/four-16-1.5-64.exact.in" "$d/four-fast6-at22-23.mask" "$rec/root.in" 11 >"$w/index11" 2>"$w/index11.log"
 test "$(LC_ALL=C sort "$w/index11"|sha256sum |cut -d' ' -f1)" = 2342b86057c6a2843128877a501126cc10b408b46ba9443112e359b5ebc9b69d
 cmp "$w/index11.log" "$rec/index11.log"
 python3 -BS "$source/select.py" "$rec/height-domain.txt" "$w/index11" >"$w/union-index.json"
 # Equal maximal components and length; ties may choose different valid witness.
 python3 - "$rec/union11.json" "$w/union-index.json" <<'PY'
import json,sys
x,y=(json.load(open(p)) for p in sys.argv[1:])
for d in x:
 for k in ('n_spans','components','fractions','cover_fraction'):assert x[d][k]==y[d][k],(d,k)
PY
 python3 -BS "$source/audit_union.py" "$d/four-16-1.5-64.json" "$d/four-fast6-at22-23.mask" "$d/actual-guarded.json" "$rec/height-domain.txt" "$w/union-index.json"
 python3 -BS "$source/refine_gap.py" "$rec/union11.json" 11 "$rec/height-domain.txt" "$rec/root.in" >"$w/gap.in" 2>"$w/gap-domain"
 cmp "$w/gap.in" "$rec/gap.in";cmp "$w/gap-domain" "$rec/gap-domain.txt"
 "$w/index" "$d/four-16-1.5-64.exact.in" "$d/four-fast6-at22-23.mask" "$rec/gap.in" 12 12 >"$w/gap12"
 test ! -s "$w/gap12"
fi
if [[ "$mode" == "--full" ]]; then
 g++ -O3 -std=c++17 "$source/height_union.cpp" -lgmpxx -lgmp -o "$w/brute"
 "$w/brute" "$d/four-16-1.5-64.exact.in" "$d/four-fast6-at22-23.mask" "$rec/root.in" 11 >"$w/raw11" 2>"$w/log11"
 cmp "$w/log11" "$rec/log.txt"
 test "$(LC_ALL=C sort "$w/raw11"|sha256sum |cut -d' ' -f1)" = 2342b86057c6a2843128877a501126cc10b408b46ba9443112e359b5ebc9b69d
 "$w/brute" "$d/four-16-1.5-64.exact.in" "$d/four-fast6-at22-23.mask" "$rec/gap.in" 12 12 >"$w/raw12" 2>"$w/log12"
 cmp "$w/log12" "$rec/gap12.log";test ! -s "$w/raw12"
 python3 -BS "$source/old_multistep.py" "$cfg" "$mask" "$entr" 5 "$hull" 5 >"$w/multi.json"
 cmp "$w/multi.json" "$rec/old-multistep.json"
 python3 -BS "$source/old_lookahead.py" "$cfg" "$mask" "$entr" 5 "$hull" "$w/multi.json" 5 50000 >"$w/lookahead.json"
 cmp "$w/lookahead.json" "$rec/old-lookahead.json"
 python3 -BS "$source/old_lookahead.py" "$cfg" "$mask" "$entr" 5 "$hull" "$w/multi.json" 5 80000 "$w/lookahead.json" >"$w/complete.json"
 cmp "$w/complete.json" "$rec/old-lookahead-complete.json"
 python3 -BS "$source/old_scc.py" "$cfg" "$mask" "$entr" 5 "$hull" "$w/multi.json" "$w/complete.json" >"$w/scc.json"
 cmp "$w/scc.json" "$rec/old-scc.json"
fi
echo 'Exact physical-line local coverage, five-stage backtracking, and 73-row sink-peeling screen replay passed.'
