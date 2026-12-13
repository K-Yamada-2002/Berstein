# Research record, 2026-12-12

This continues [the last question in #68](https://github.com/K-Yamada-2002/Berstein/blob/efb51a929c03c71fae419a16aa1c85601997d61c/research/2026-12-12-period12/experiments.md#follow-up-after-67-bound-only)
from Berstein `51c1d64728649080428ce31b5e9aff7b1cdb4333`. The
read-only submodule stays at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
All computations were bounded and local. The earlier blanket ban
`3111312` was interrupted and remains **unknown**. Here we add only
`31113122` and its reversal to the eleven bans of #67. This gives the
same sharp guard, now with a complete proof for the more permissive
language.

## Verification from the repository root

```sh
here=research/2026-12-12-keep3
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

The [full replay](verification.json) completed. It regenerates the
graph in an empty temporary directory, checks SHA-256 for that graph
and the decoded frozen rows, and uses no search executable or cached
dependencies. The closure checks and entrance check are independent
of the comparison against quarter bins. The latter was added after
the first full replay. Both replays agreed on every shared field.
See [the proof](README.md) for the exact comparisons and passage to
infinite digit sequences.

## Optional rediscovery

Use a little-endian machine for the discovery mask. The verifier itself
decodes each byte explicitly. The commands below use the graph sources
of 2026-11-29, the search and cuts from #66 and the last saved mask from
#67, all at the Berstein base commit recorded above.

```sh
set -eu
src="$PWD/research/2026-11-29-evening-palindrome/src"
base="$PWD/research/2026-12-12-adaptive-bins"
sol="$PWD/research/2026-12-12-adaptive-selective10"
here="$PWD/research/2026-12-12-keep3"
work=$(mktemp -d)
cd "$work"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory 2 --depth 4 \
    --spine 10 --grid 64 --width 155 --pitch 509/500 --shape-steps 12 >"$1.log"
  python3 -B "$src/bands-atomic.py" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
g=1313,3131,21312,31113121,12131113,21113121,12131112,1111131213,3121311111,1111131212,2121311111
make_graph parent "$g"
make_graph keep "$g,31113122,22131113"
python3 -B "$here/lift.py" "$sol" parent keep keep.seed
patch -s -o search.cpp "$base/search.cpp" <"$here/search.patch"
c++ -std=c++17 -O3 -I "$src" search.cpp -o search
python3 -B "$base/cuts.py" keep.json 8 >eight.cuts
./search keep.dat keep.bin 1.018 155 8 0 55 .768 keep.seed >keep.s
./search keep.dat keep.fixed 1.018 155 8 0 36 .765 eight.cuts keep.bin >repair.s
```

The [initialization](lift.py) maps each new representative to the old
state determined by its longest old suffix, parity and last two digits.
If either of the two extremal dyadic tail enclosures changes, reset all
atoms involving that side to present. This occurred for 30 side states.
Other pairs start with the corresponding old mask. The mapping is only
a search heuristic, and might lose viable rows. The [search patch](search.patch)
adds a floating seed input, raises the side count limit, shares stored
axes and writes checkpoints every eight sweeps. The original checker
does not use this patch.

| Stage | Last sweep | Stored rows | SHA-256 of raw mask |
|---|---:|---:|---|
| Seed | 0 | 98,651,365 | `7acb09a68e2082db909ca81adeaf5a8802d38a7659e93c9dbd76fced577e5e36` |
| Floating, zero changes | 41 | 86,330,805 | `13c35503f7e8547050b81806c1523d968957d9dd7a0221674aca35348a366331` |
| Repair, zero changes | 10 | 86,287,631 | `019bbbc052bca48c695cae5459cc2eab1f12c43f3063e7587e2dbefcefeafe34` |

Starting from `1112/1211`, `1122/1331` and `1121/1322`, extend
the wider available side by at most seven extra digits in total.
Use the affine images of consecutive adopted atoms to look for
overlaps working down from 4.35071. One run sufficed. The exact
result is pinned directly in [chain.json](chain.json). Verification
uses the prescribed run, with no optimization or root search.

A bounded comparison of the same mask with four pieces was stopped
after five uncovered pieces. For the first one, [quarter.py](quarter.py)
gives an exact witness to the failure of the common-run test at one
choice of shapes and ratio. No claim is made about maximal masks.

The next question is whether a longer word around the extremal center
`1111 3 12131111` can exclude this pair while keeping a closed chart
and an entrance overlapping the new interval. Neither the present
guard nor the quarter-bin obstruction decides this.
