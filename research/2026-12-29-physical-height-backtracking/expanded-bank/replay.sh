#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
repo="$(cd "$1" && pwd)"
P="$repo/research/2026-12-29-physical-height-backtracking/receipts"
export PYTHONPATH="$repo/research/2026-12-29-physical-height-backtracking/source"
w="$(mktemp -d)"; trap 'rm -rf "$w"' EXIT
(cd "$here"; sha256sum -c SHA256SUMS >/dev/null)
mkdir "$w/old"
tar -xzf "$repo/research/2026-12-29-old-chart-local-diagnostic/exact-replay.tar.gz" -C "$w/old"
old="$w/old"; (cd "$old"; sha256sum -c SHA256SUMS >/dev/null)
cfg="$old/data/old-f4-fine.json";mask="$old/checkpoints/lost-root-donor.mask";entr="$old/receipts/old-entries-audit.json";hull="$old/data/old-f4-hull.txt"
gzip -dc "$here/expanded.json.gz" > "$w/reference.json"
test "$(sha256sum "$w/reference.json"|cut -d' ' -f1)" = c6fbfbfd1a4e03c2c0eeb2ef5dfbb930892ef87c97cc992bac0fbb96d893524b
if [[ "${2:-}" == --regenerate ]]; then
  python3 -B "$here/expand.py" "$cfg" "$mask" "$entr" 5 "$hull" "$P/old-multistep.json" "$P/old-lookahead-complete.json" 150 >"$w/regenerated.json" 2>"$w/expanded.log"
  cmp "$w/reference.json" "$w/regenerated.json"
  cmp "$here/expanded.log" "$w/expanded.log"
fi
python3 -B "$here/expanded_audit.py" "$cfg" "$mask" "$entr" 5 "$hull" "$w/reference.json" "$P/old-multistep.json" "$P/old-lookahead-complete.json" |cmp "$here/expanded-audit.log" -
for p in actual_paths actual_paths_audit; do
 python3 -B "$here/$p.py" "$cfg" "$mask" "$entr" 5 "$hull" "$P/old-multistep.json" "$P/old-lookahead-complete.json" "$w/reference.json" 12 500 >"$w/$p.json" 2>"$w/$p.log"
 cmp "$here/actual12.json" "$w/$p.json"
 cmp "$here/actual12.log" "$w/$p.log"
done
echo 'Expanded representative graph and actual finite-path obstruction independently reproduced.'
for p in terminal_diagnose terminal_audit; do
 python3 -B "$here/$p.py" "$cfg" "$mask" "$entr" 5 "$hull" "$P/old-multistep.json" "$P/old-lookahead-complete.json" "$w/reference.json" "$here/actual12.json" >"$w/$p.json" 2>"$w/$p.log"
done
python3 "$here/compare-terminal.py" "$w/terminal_diagnose.json" "$w/terminal_audit.json"
python3 "$here/compare-terminal.py" "$here/terminal.json" "$w/terminal_diagnose.json"
for p in atom_bank atom_bank_audit; do
 python3 -B "$here/$p.py" "$cfg" "$mask" "$entr" 5 "$hull" "$P/old-multistep.json" "$P/old-lookahead-complete.json" "$w/reference.json" >"$w/$p.json" 2>"$w/$p.log"
 cmp "$here/atoms.json" "$w/$p.json"
done
echo 'Terminal exits and atom-level peeling matched.'
