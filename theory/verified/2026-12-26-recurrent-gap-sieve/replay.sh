#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
g++ -O3 -std=c++17 compressed-opt.cpp -lgmpxx -lgmp -o "$work/find"
g++ -O3 -std=c++17 independent_caps.cpp -lgmpxx -lgmp -o "$work/check"
g++ -O2 -std=c++17 graph_test.cpp -o "$work/graph-test"
"$work/graph-test" > "$work/graph-cases.jsonl"
python3 -BS graph_audit.py "$work/graph-cases.jsonl" | diff -u graph-audit.json -
g++ -O2 -std=c++17 grid_fixture.cpp -lgmpxx -lgmp -o "$work/grid-fixture"
"$work/grid-fixture" > "$work/grid-cases.jsonl"
python3 -BS grid_audit.py "$work/grid-cases.jsonl"
g++ -O2 -std=c++17 cap_fixture.cpp -lgmpxx -lgmp -o "$work/cap-fixture"
"$work/cap-fixture" | diff -u fixture.json -
for spectrum in M L; do
  "$work/find" 4.080492 45 24 "$work/a-$spectrum.bans" audit "$spectrum" > "$work/a-$spectrum.json"
  "$work/find" 4.08050004 45 24 "$work/b-$spectrum.bans" audit "$spectrum" > "$work/b-$spectrum.json"
  diff -u known1.bans "$work/a-$spectrum.bans"
  diff -u known2.bans "$work/b-$spectrum.bans"
  "$work/check" 4.080492 "$work/a-$spectrum.bans" "$spectrum" 18
  "$work/check" 4.08050004 "$work/b-$spectrum.bans" "$spectrum" 18
done >"$work/caps.jsonl"
diff -u compact-caps.jsonl "$work/caps.jsonl"
printf '2\n' > "$work/bad.bans"
if "$work/check" 4.080492 "$work/bad.bans" M 18; then
  echo "ERROR: unjustified ban accepted"; exit 1
fi
# Check the discovery seed validation as well.
if "$work/find" 4.080492 0 18 "$work/bad.bans" rebuild L; then
  echo "ERROR: unjustified discovery seed accepted"; exit 1
fi
echo 'compact component, quotient, cap and negative tests passed'
