# Discovery log, 2026-12-13

All code reused for the proofs was present at Berstein
`936f2c4c713a82acbd2f20afd36f1cee8e0c0ef9` ([#69](https://github.com/K-Yamada-2002/Berstein/pull/69)).
The [December 10 width bound](../2026-12-10-finer-target-gap-width/README.md)
is from `1da0ffa6bbab62c92f10a02a85e50e9ad0be5267`. The upstream
submodule remains read-only at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
No step here requires the new interval proof on this branch.

## Discovery only

[discover.cpp](discover.cpp) combines the two floating-point searches.
It grows the wider arm and clips the range of the mark against lower
bounds on visible competing positions. In `spans` mode it sorts the ends
of the remaining enclosures and ranks short stretches by low overlap
count, breaking ties by longer length. A zero is a suggestion for exact
checking. In `points` mode it pads the current word with 2s and picks
peaks greedily, reporting residual intervals to process at finer scales.
The visit limits are per invocation. None of these counts is a proof
input. Floating-point proposals may vary across platforms.

Run the optional proposals from the repository root.

```sh
here="$PWD/research/2026-12-13-gap-count"
prior="$PWD/research/2026-12-09-gap-40806-five"
net="$PWD/research/2026-12-09-target-gap-width"
work=$(mktemp -d)
cd "$work"
c++ -std=c++17 -O3 "$here/discover.cpp" -o discover
echo '4.08062974668 4.0806307' | ./discover spans 1e-10 1800000 170 > c1
echo '4.1 4.12' | ./discover spans 0.00001 1000000 60 > a1
awk '{print $2,$3}' a1 | ./discover spans 5e-8 1200000 50 > a2
awk '{print $2,$3}' a2 | ./discover spans 2e-10 1600000 40 > a3
c++ -std=c++17 -O3 "$net/point-net.cpp" -o net
./net 4.07999998 4.08039 78004 1100000 25 > west-a
./net 4.08039 4.08062976 47952 1000000 25 > west-b
python3 -B "$here/unfilled.py" | ./discover spans 1e-10 600000 200 > extended
```

The three passes `a1`, `a2`, `a3` on selected parts of the Berstein
range gave minimum observed counts 8, 34 and 139. They are inconclusive
about the presence of gaps or intervals. The two runs to the left of
the fine window left 19 runs of unfilled bins. The discovery search
expanded each run on both sides by $6\cdot10^{-9}$.

For the first 22 proposals in `c1` and 11 in `extended`, keep the
middle three fifths of each as [probe intervals](proposals.tsv).
The old routines give possible extremal arms on both sides.

```sh
cp "$here/proposals.tsv" gaps.tsv
awk '{print $1}' gaps.tsv | xargs python3 -B "$prior/search-ends.py" > narrow.log
awk '{print $1}' gaps.tsv | xargs python3 -B "$prior/wide-ends.py" > wide.log
```

For each selected pair use the lower bound from `core.endpoint_hull`, truncate
at 22 decimals and add and subtract $10^{-18}$ to form a collar.
For `g108` on the right use the [November 30 pair and collar](../2026-11-30-gap-4080500/README.md).
All 52 selected endpoints passed the [two exact checks](README.md).
The unselected probes, including `g19` and `g111`, are unnecessary for
the count. No absence of a smaller gap is inferred.

## Filling the intervals between selected endpoints

Continue in the same temporary directory. The 18 [fine ranges](ranges.txt)
are cut from `[4.0806297498,4.0806310002]` at the outer ends of the
selected collars. The eight [western ranges](west.txt) were the
remaining long steps after adding the coarse endpoints to the two
initial lists and using a provisional join near 4.08062974988.

```sh
./discover points 2000000 9.95e-11 7e-10 < "$here/ranges.txt" > part1 2> holes1
awk '/residual/ {print $2,$3}' holes1 | ./discover points 2500000 9.95e-11 5e-11 > part2 2> holes2
awk '/residual/ {print $2,$3}' holes2 | ./discover points 250000 9.95e-11 4e-12 > part3 2> holes3
LC_ALL=C sort -k1,1 part1 part2 part3 | awk '{print $2}' > words
shasum -a 256 words
./discover points 500000 9.99e-9 5e-10 < "$here/west.txt" > ref1 2> rh1
awk '/residual/ {print $2,$3}' rh1 | ./discover points 500000 9.99e-9 5e-12 > ref2 2> rh2
awk '{print $2}' ref1 ref2 | diff -u "$here/fill.txt" -
```

An initial second pass capped at 1,150,000 visits was interrupted.
The completed three passes with the limits above returned 14,230,
2,486 and 3 words. The 16,719 ASCII lines, including final newline,
have SHA-256 `0dfeab07ab29d2ff7eb927669ee92abac981a5214cf50e419805de4b5245866b`.
They are stored as base64 parts of one XZ stream. The two western
passes produced 15 words. The combined program reproduced both word
lists locally. For verification use only the [two replay commands](README.md#reproduce).
The second runs 39 serial shards with at most 100,000 bins each,
30 times the number of bins as the search budget, and depth parameter 28.

**Next questions.** What changes at $9.9\cdot10^{-9}$ in the broad
window? Refine the long steps and the bridge first. For the conjecture
the open problem is still to exclude or exhibit much smaller gaps
above 4.1. Neither the counts below 4.1 nor the floating-point passes
give an answer.
