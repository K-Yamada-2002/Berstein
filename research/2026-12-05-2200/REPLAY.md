# Reproduce the 22 JST investigations

## Immutable inputs

- Berstein main: `7b76e815972c9a1eca45f0bbe38c8147dcb451f1` (#49 finite-window repair).
- Original read-only V1 submodule: `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
- Older search and guard resources: PR #25 parent
  `71d842cf5febfcf3d80bf9db5c661d9ac108e063`, especially
  `research/2026-12-05-1500/BUILD-REPLAY.md` and its source kits.
- New Base64/tar archive contains only source and compact receipts,
  no release bitmap. Extract in a scratch directory:

```sh
cat kit/numerical-22-kit.tgz.b64.part-* | base64 -d > numerical-22-kit.tgz
echo '48a2fd723f7e0bf49ae1d8817d556571ab3ff488ae1af9fc9b3b9d5a1cc0e0c8  numerical-22-kit.tgz' | sha256sum -c
mkdir lab22
tar -xzf numerical-22-kit.tgz -C lab22
(cd lab22 && sha256sum -c SHA256SUMS)
```

Build numerical input and guard sources from the 15 JST kit before
using the related new scripts. None of the following changes how the
stock finite witness checker accepts a proof family.

## Guard and rooted gap

The following scripts run from the extracted `src` directory. With
`S` the unpacked Dec 5 15 JST source kit and `W` the O6 chronological
words in README:

```sh
W=1313,3131,21312,311131213,312131113,131212131,131113
python3 "$S/directed-graph-guard.py" 4.37346 20 121213/111312 "$W" --bulk-only
node audit-conditional-direct.mjs
node audit-conditional-wide.mjs
python3 exact-root-hole.py 4.372846 4.372849 "$W" 11133/12132,11133/12133 > exact-hole.json
python3 sharp-root-hole.py exact-hole.json
python3 oriented-hulls.py 4.372846 4.372849 5 > o6-hole-census5.json
python3 oriented-hulls.py 4.372846 4.372849 6 > o6-hole-census6.json
python3 screen-roots.py "$S" 4.372 o6-hole-census5.json o6-hole-census6.json > o6-hole-guards.json
python3 point-in-relative-hole.py
node "$S/directed-graph-guard.mjs" 1093/250 20 121212/111311 "$W"
```

The short alternate roots have a t-dependent guard, so reusing the old
unconditional checker at the target floor is intentionally a negative
control. To reproduce the witness:

```sh
python3 oriented-hulls.py 4.373470 4.373476835167 5 > o6-root-census5.json
python3 oriented-hulls.py 4.373460 4.373476835167 6 > o6-root-census6.json
python3 screen-roots.py "$S" 4.37346 o6-root-census5.json o6-root-census6.json > o6-guards-aggressive.json
python3 conditional-roots.py o6-guards-aggressive.json 4.37346 4.373476836 --depth 8 --cases 8000
python3 conditional-witness.py
```

For global necessary scans `bash run-outer.sh r7square target`
and the other five case IDs from `experiments.tsv` create the corresponding
`*.cuts` and summary. `python3 audit-rivals.py --limit 1000 *.cuts` runs
the exact fraction controls and an explicitly bounded independent audit.
Outer cover budget does not become a membership claim.

## Point net

```sh
g++ -O3 -std=c++17 select-points.cpp -o select-points
g++ -O3 -std=c++17 bucket-points.cpp -o bucket-points
bash make-buckets.sh bridgeO6 O6 11133/12132 4.373460 4.373476835167 11 50000
bash make-buckets.sh mid131 131 11121/11112 4.24589 4.24591 10 60000
bash make-buckets.sh conditionalO6 O6conditional 121213/111312 4.37346 4.373476836 9 10000
node audit-cloud.mjs bridgeO6.points.jsonl O6 11133/12132 4.373460 4.373476835167
node audit-cloud.mjs conditionalO6.points.jsonl O6conditional 121213/111312 4.37346 4.373476836
python3 refine-point-cloud.py mid131.points.jsonl mid131.bcloud.json 300 > r1.json
python3 merge-extras.py r1.points.jsonl mid131.points.jsonl r1.json
python3 refine-point-cloud.py r1.points.jsonl mid131.bcloud.json 120 > r2.json
python3 merge-extras.py r2.points.jsonl r1.points.jsonl r2.json
python3 refine-point-cloud.py r2.points.jsonl mid131.bcloud.json 120 > r3.json
python3 merge-extras.py r3.points.jsonl r2.points.jsonl r3.json
node audit-cloud.mjs r3.points.jsonl 131 11121/11112 4.24589 4.24591
python3 binary-dimension.py
```

The approximate proposer can pick different witnesses across platforms.
All claims depend on the subsequent actual exact verification and
reported maximum spacing, not on the selector or candidate count.

## Shape and successor controls

Reuse the 15 JST kit's generated `rect-menu.cpp` and unrelated stock
checker, and place the pinned source `generate-selective.py`,
`bands-atomic.py`, `add-balanced.py` and
`audit-input-unfolded.py` in `src/fab/`. Place new scripts from this kit
alongside the files of the old kit. From `src/` generate and build the
new variants:

```sh
python3 make-variable-memory.py
python3 make-alternative-roots.py
python3 multi-ratio.py
g++ -O3 -std=c++17 -pthread rect-menu.cpp -o ../lab/scoped
g++ -O3 -std=c++17 -pthread alt-roots.cpp -o ../lab/scoped-or
g++ -O3 -std=c++17 -pthread prune-midpoint.cpp -o ../lab/midpoint
g++ -O3 -std=c++17 -pthread prune-multi.cpp -o ../lab/multi
cd ..
mkdir -p lab/adaptive131 lab/neutral131 lab/a3 lab/a1 lab/d6
bash src/build-variable.sh lab/adaptive131 11,21,13
bash src/build-variable.sh lab/neutral131 22,23,33
```

Run `build-mid.sh` from this same parent directory. Its memory 1 and
3 controls both use depth 4. For the deep memory 2 control generate
the graph with depth 6; its first midpoint run stops on the oversized
literal pair-list index. Trim that list (without changing any active
move), copy the same entry and bitmaps, audit with `audit-trim-numpy.py`,
and run `midpoint` in the trimmed directory. Use the same `run-fresh.sh`
on the surviving mask with its original demand. This is diagnostic; a
root still present after a necessary pass is not verified.

For O6 exact graph building and proof boundary, see the pinned 15 JST
replay kit. The reflected and hole-bypass controls use the same packed
54×64 rectangle as O6, but different pairs of actual arms. To build a
candidate entry with `entry-oriented-rect.py` provide the protected band,
the packed availability, and `RECT_ENTRY=1`. Keep the separate
conditional check in place for the changed roots. If testing alternative
single-atom roots with `entry-choices.py`, each returned row separately
covers the entire same slab. No element of a multi-atom conjunctive
root may be silently promoted to a singleton. `ALTERNATIVE_ROOTS=1`
changes only when search stops and which recorded-core candidate is
extracted; a proof still requires stock verification of the output
bitmap and independent physical entry. See `RUNS.md` (terminal follow-up)
for exact per-run scope and outcomes.

Do not regenerate or update the public figure from these results.
