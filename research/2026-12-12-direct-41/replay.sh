#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
case ${1:-} in ""|--quick) ;; *) exit 2 ;; esac
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../.." && pwd)
src="$root/research/2026-11-29-evening-palindrome/src"
ref="$root/research/2026-11-26-atomic-floor"
mixed="$root/research/2026-11-27-mixed-floor"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
cxx=${CXX:-c++}
bans=131,2132,3132,2312,2313
"$cxx" -std=c++17 -O3 "$root/upstream/Markov_interior/old/kernel.cpp" -o kernel
"$cxx" -std=c++17 -O3 -I "$src" "$here/necessary.cpp" -o sieve
check_hash() {
  python3 - "$1" "$2" <<'PY'
import hashlib, pathlib, sys
assert hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest() == sys.argv[2]
PY
}

short_search() {
  python3 -B "$src/generate-selective.py" small "$bans" --memory "$1" --grid "$2" \
    --width "$3" --pitch "$4" --depth 2 --spine 0 --shape-steps 10 >small.log
  check_hash small.dat "$5"
  ./kernel small.dat small.result --round-limit 24 >rounds
  python3 - "$6" <<'PY'
import json, sys
with open("small.result") as f:
    r = json.load(f)
assert not r["round_limit_reached"] and not r["closed_family_found"]
assert r["surviving_states"] == 0 and len(r["round_counts"]) == int(sys.argv[1])
print("short search", r["round_counts"])
PY
}
short_search 1 32 28 11/10 542cb647bcdd02eb636aaf0549e16c22407de1aba5b47eb054916361f453d90b 11
short_search 2 64 70 26/25 27fcdead911b6a4a1d87f8f97d61d8bb7e87f1a7ccd915a792bb62e351d617ea 14

opts=(--memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10)
# Reproduce only the input and mask from the mixed-floor certificate.
sed "s/('1221','1332')]/('1221','1332'),('12','12'),('11','132'),('11','133')]/" \
  "$ref/generate.py" >control-gen.py
python3 -B control-gen.py base 1313,3131,21312 "${opts[@]}" >control.log
python3 -B "$ref/bands-atomic.py" base atomic
python3 -B "$ref/add-balanced.py" atomic control 3/2
check_hash control.dat 30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2
python3 -B "$ref/pack.py" unpack "$mixed/adopted.bits.xz.b64" frozen.bin \
  0f86154d2aa6a1986dc32e637b53506e845aac1bcba2aecdafe90aefacd33d93
python3 -B "$here/powers.py" control.json >cuts
./sieve control.dat cuts 1 frozen.bin

for variant in 32 64 w9; do
  case "$variant" in
    32) n=32; hash=c790df8afe7742e50b0ed845b2fe9825a75e89bb81a7408e4bdda2039267b4e5 ;;
    64) n=64; hash=42def0b0e5e724868ac422447e07257155b52d3c8236922c4a41d2174e12822d ;;
    w9) n=32; hash=2bc0572f45c9056bed068453a79f117e38b9c3c8cfe247e407a6ee7fe5779f65
        bans=131,2313,3132,23121,12132,22312,21322,21323,32312 ;;
  esac
  python3 -B "$src/generate-selective.py" base "$bans" "${opts[@]}" --grid "$n" >generate.log
  python3 -B "$src/bands-atomic.py" base atomic
  python3 -B "$src/add-balanced.py" atomic input 3/2
  check_hash input.dat "$hash"
  python3 -B "$src/audit-input-unfolded.py" input.dat input.json
  python3 -B "$here/guards.py" input.json
  python3 -B "$here/powers.py" input.json >cuts
  if [[ ${1:-} == --quick ]]; then
    echo "Skipping the full-menu elimination for $variant"
    continue
  fi
  ./sieve input.dat cuts 18 | tee rounds
  cmp rounds "$here/rounds-$variant.txt"
done
