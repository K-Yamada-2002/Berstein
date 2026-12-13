# Search and verification record, 2026-12-13

Base Berstein `e517758adf08dd9bdfb43e0c1c99df626c4025d7`
([draft #79](https://github.com/K-Yamada-2002/Berstein/pull/79)).
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` was kept
read-only. The graph, table generators and earlier checks are from
this base. All runs were bounded locally. No interval, gap, registry
entry or figure change is claimed here.

## Replays from the repository root

```sh
here=research/2026-12-13-angular-slices
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
python3 -B "$here/length.py" | diff -u "$here/length.json" -
python3 -B "$here/memory.py" | diff -u "$here/memory.json" -
python3 -B "$here/controls.py"
```

Use ordinary Python with assertions enabled. The first replay uses
the dependencies of [moving bands](../2026-12-13-moving-bands/experiments.md)
including Node, `patch` and C++17. The [exact return check](returns.py)
and [length comparison](length.py) use only the Python standard
library. For the length lower bound use the noncentral guard in the
first replay too. An optional `--levels FILE` on `verify.py` checks
the SHA-256 of an existing table before repeating the row checks.

The full replay reconstructs the graph, rechecks the two radius-12
guards, and generates the table with the same 26 states, 155
negative bins at pitch $509/500$, two sub-bins, grid 64, depth four
and spine ten as in the preceding record. The row check covers
6,105,675 rows including 379,767 splits and 1,222 retries with zero
failures. The graph and level hashes are unchanged.
The [projection patch](coupled.patch) is applied to
[project.cpp](../2026-12-13-moving-bands/project.cpp) in a temporary
directory. The underlying calls use `boxes` containing $P-w,P+w$
on one line with $P=109107459634934$, $w=15000,5000$ respectively.

```sh
./coupled graph.dat levels 100000000000 boxes 0 233624230669 267401227876
./coupled graph.dat levels 100000000000000 boxes 0 236420980436 236440180436
```

Both signs of both windows completed with 5,650,504 runs in all.
The [record](verification.json) gives sign, count, peak visits,
least and greatest used levels, final tree size and total visits.
The projections were also run with `--levels work/cedar/levels`
during the initial return search. The final words change the scale
cover only. See the [proof](README.md) for the error at each
projection, the choice of words and the infinite realization.

The [controls](controls.py) compare 4,941 direct rational heights
against the scaling identities at three pairs of tails and $0,1,15$
extra repetitions. They use every direct seed and 480 cyclic
choices of triples including every word from every layer.
They check 296 ambiguous prefix pairs through depth 12 by raw
matrix products and direct fractional bounds without dominance
pruning. Replacing one seed by a duplicate and removing one
specific row of the length table both caused rejection as required.

## Searches leading to the certificates

Reproduce the optional floating selection and compare the files.

```sh
mkdir -p work
python3 -B "$here/discover.py" work/angular-words
for f in 34.txt 35.txt layers.txt
do
    cmp "$here/$f" "work/angular-words/$f"
done
```

All three files matched. Start with the matched form after
`11 / 11`, read the arms in the order of the [fiber graph](../2026-12-13-fiber-density/pressure.py)
and complete by simple returns. Search total extension length
36 before completion gave 19,176 candidates and a 35-seed cover.
At length 40 there were 73,512 candidates and the circular
spacing search reached 34. A search using all gains in increasing
order also had an initial radius about $1.7167\cdot10^{-24}$ for
35 words. No optimal radius is asserted. The proof of minimality
of 34 uses only the width and the prescribed simple return.

The projection with $B=10^{11}$ and $w=300000$ hit the tree
limit on the full first window. Wider trial boxes at $3000000$
and $30000000$ stalled on a shorter test. A trial for $B=10^{15}$
with $w=100$ stalled at 236438980436 at the 12,000 visit cutoff.
These are unknown. With the new joint endpoint enclosure the
second accepted window could start at 236420980436.

For the three layers, search length 24 gave 680 raw choices.
A preliminary trial multiplying two lists of 1,000 gains did
not cover all logarithmic phases. The first successful layered
test retained 160, 155 and 480 choices in backward order with
intermediate radii $10^{-5},2\cdot10^{-5}$. Its successive
unions had 88, 3,864 and 1 components. Bounding the largest
gain by the product of the three separate maxima gave radius
$10^{-43}$. Recording the required exponents separately improved
this estimate. The following exploratory values are approximate
right endpoints at exponent 19. A prefix at 19 alone would not
give a radius without the complete cover at 20.

| Backward counts | Radii in millionths | First component through |
|---|---|---:|
| 160, 155, 480 | 10, 20 | 2.769 |
| 260, 240, 480 | 10, 20 | 9.599 |
| 315, 265, 600 | 11, 26 | 9.605 |
| 200, 200, 480 | 26, 31 | 9.604 |

One exploratory merge with a 20,000-interval trigger was interrupted
when the merged list exceeded the trigger. A batched merge completed.
The final choice uses the last row, checking coverage through 9.6 at
19 and the full turn at 20. Every comparison in the proof is rational.

For [local comparisons](length.md), the free signed comparison
initially advanced on just one side through the last digit. At
$\epsilon=10^{-43}$ this gave an upper bound of 174.
A test of both overlapping windows reduced it to 173. Three
different low words were needed in the displayed construction to
account for the positions of the high word's mark. Following
the slow eight-step returns suggested eigenvectors as additional
lower bounds. The closed family uses 53 rows and works for all
$n$, including $n=0$. An earlier independent test with 67 columns
at 63 live vertices was superseded by this one family. The
[graph-size bounds](memory.md) use strict pressure inequalities
from the earlier 151-ban and 115-ban graphs, repeated and compared
against their complete saved output.

## Longer successor search, still open

The floating pilot from the preceding record was extended to a
bounded recursive traversal. It tests a selection of extensions
through nine digits using the larger side first and sometimes
the other side. The pilot has no role in any of the proofs.
From the repository root use a new scratch directory.

```sh
grid="$PWD/research/2026-12-13-projective-search/grid"
here="$PWD/research/2026-12-13-angular-slices"
mkdir -p work/angular-pilot
cd work/angular-pilot
python3 -B "$grid/charts.py" --pilot > graph
patch -s -o pilot.cpp "$grid/sieve.cpp" < "$grid/pilot.patch"
patch -s -o walk.cpp pilot.cpp < "$here/walk.patch"
c++ -std=c++17 -O3 walk.cpp -o walk
(ulimit -t 46; ./walk 20 .13 1 192 9 2500 1.06 140 w1 < graph > w1.log)
(ulimit -t 55; ./walk 13 .202 1 64 9 3500 1.06 130 w2 < graph > w2.log)
```

The first run stopped at the CPU limit after pass 84 with 804,437
cells left, hence unknown. The second was empty at pass 61, also
on replay from the patch. Neither result excludes a closed family
for nine digits. The [previous exact exclusion](../2026-12-13-projective-search/grid.md)
is specific to its original five-digit grid.

**Next unresolved question.** Can the 34 sequences reuse a single
successor cover on a smaller window by letting the target cuts
depend on the common angle, as in the drift estimate? One needs
zero error for both signs and all sufficiently late terms. The
complexity of recognizing all words of bounded height does not
exclude a construction selecting only some of them.
