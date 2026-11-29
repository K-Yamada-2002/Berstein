#!/usr/bin/env bash
# Run from an existing checkout of the private draft, with main commit
# ecf294ef83f85b3e87e6bd2cbea2376ed1a0aa48 available as a git object.
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd)
Repo=$(git -C "$R" rev-parse --show-toplevel)
P=$(cd "$R/../2026-11-28-evening-lower-charts/src" && pwd)
O=$(realpath -m "$1")
mkdir -p "$O"/{reference,original,upper,fold,fine,surgical}
base_ref=c8d405e7451c8605b46434428c399c6e85020cd7
base_path=research/2026-11-28-surgical-cap
for i in 0 1 2; do git -C "$Repo" show "$base_ref:$base_path/adopted.bits.xz.b64.part-$i";done > "$O/reference/raw.b64"
gen(){
  local name=$1 rules=$2
  (cd "$O/$name"
  python3 "$P/generate-selective.py" base "$rules" --shape-steps 10
  python3 "$P/bands-atomic.py" base atom
  python3 "$P/add-balanced.py" atom candidate
  python3 "$P/ratio-grid.py" candidate)
}
REF=1313,21312,311131213,312131113,3131
gen reference "$REF"
cd "$O"
python3 "$P/pack.py" unpack reference/raw.b64 reference/closed.bin c186ca5a33c9b58b852fb73a748dd5c94a4e7efc35d4b76f7705951c24ae71e4
printf '%s\n' '08e5d17013fcb9b6ddf398952111551b08db2ea2cf2af212ab43471c7efd8f82  reference/candidate.dat' | sha256sum -c
gen original 131,132,231
gen upper 1313,3131,21312,31113121,12131113
gen surgical "$REF,131212131"
python3 "$P/seed-quotient.py" reference/candidate.json original/candidate.json reference/closed.bin original/seed.bin
python3 "$P/seed-quotient.py" reference/candidate.json surgical/candidate.json reference/closed.bin surgical/seed.bin
for mode in plain folded; do
  flag=(); if [[ $mode = folded ]]; then flag=(--fold13); fi
  python3 "$R/src/generate-fold13.py" "fold/${mode}-base" original/candidate "${flag[@]}"
  python3 "$P/bands-atomic.py" "fold/${mode}-base" "fold/$mode"
  python3 "$P/ratio-grid.py" "fold/$mode"
  python3 "$R/src/audit-fold13.py" "fold/$mode.dat" "fold/$mode.json"
done
cmp original/candidate.dat fold/plain.dat
python3 "$R/src/project_seed.py" fold/plain.json fold/folded.json original/seed.bin fold/projected.bin
python3 "$R/src/refine_ratio.py" fold/folded fine/candidate fold/projected.bin fine/seed.bin
python3 "$R/src/audit-fold13.py" fine/candidate.dat fine/candidate.json
cat "$P"/../restart-late/top22-[0-9][0-9] > upper/base22.b64
python3 "$P/pack.py" unpack upper/base22.b64 upper/base22.bin 767e1ad32a81ea02af75769550e0ccc90919ae9dc73c38263f0ac94fe0f42340
cat "$P"/../terminal/top-final-[0-9][0-9] > upper/top28.delta.b64
python3 "$P/delta_checkpoint.py" apply upper/base22.bin upper/top28.delta.b64 upper/seed.bin --expect-base 767e1ad32a81ea02af75769550e0ccc90919ae9dc73c38263f0ac94fe0f42340 --expect-final 7f6d43c3bd9261ffd0ceb6298636e0993b1e41f3f7dc41bb75d65b74b3ff055a
for mode in phase expand; do
  patch --silent -o "relative-$mode.cpp" "$P/relative-cached.cpp" "$R/src/relative-$mode.diff"
  g++ -O3 -std=c++17 -pthread "relative-$mode.cpp" -o "search-$mode"
done
g++ -O3 -std=c++17 -pthread "$P/relative-cached.cpp" -o search-cached
for mode in delta direct; do
  file="$R/src/audit-$mode.cpp";if [[ $mode = direct ]]; then file="$P/audit-direct.cpp"; fi
  python3 "$R/src/safe_ratio_guard.py" "$file" "audit-$mode-safe.cpp"
  g++ -O3 -std=c++17 "audit-$mode-safe.cpp" -o "audit-$mode-safe"
done
python3 "$R/src/make_demand.py" "$P/audit-trace-deps.cpp" demand.cpp
g++ -O3 -std=c++17 demand.cpp -o demand
sha256sum upper/candidate.dat upper/seed.bin fold/folded.dat fold/projected.bin fine/candidate.dat fine/seed.bin surgical/candidate.dat surgical/seed.bin > pins
