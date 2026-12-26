# Shape-dependent rows, rooted denominator support, and alternative local proofs

26 December 2026. A new representation of the recursive covering table,
**not a closed certificate for a new interval**. This folder provides
a portable source fixture and independent exact replay. Larger exploratory
runs and their unclosed checkpoints are kept separately.

## 1. Shape-dependent donor keys

The width-ratio chart of the earlier [proof](../2026-12-20-width/README.md)
describes each arm by its continuation state and past-denominator shape
$q=c/d$. A row previously covered its normalized height run for every
shape in the full state hull, with a prescribed width-ratio bin.
Instead split one or both shape hulls into closed cells, and add the
cell indices to the row key. A base row may also remain coarse; the
partition of every base row and the direction of refinement are fixed
for a given certificate.

For an appended finite CF word with matrix
$F=(a,b;c,d)$, the new shape in the selected arm is exactly
$$q'=(qa+c)/(qb+d).$$
The same formula with the identity matrix covers a zero-digit
restriction. The image of a closed input shape interval is bounded by
its two endpoints, since the map is monotone (the determinant is
nonzero and the denominator positive). For each admissible child
width-ratio bin, intersect height runs over **all** destination shape
cells intersecting these images. If normalization exchanges the
arms, exchange both state and shape-cell indices; when one axis is
coarse, use its full hull. The resulting height run is valid for the
actual child shape regardless of which incident closed cell contains
a shape exactly on a boundary. Requiring more cells can only weaken
the inner proof. The old projective-coordinate and width inequalities
are unchanged; they apply on the narrower parent boxes. Any strictly
positive local cover is still a conditional assertion about its
captured donor runs.

A closed collection under this rule gives the old physical descent:
zero-digit restrictions are acyclic (at most two consecutive, since
their destinations have no further restriction), so there are
infinitely many actual digit extensions. Finitely many state hulls
have positive tail widths; the compact width-ratio range prevents one
arm from shrinking forever while the other stays fixed. Both prefix
lengths tend to infinity, the physical cylinders shrink to zero,
and their unique tails realize the original height. As before,
one needs an independently checked physical root, noncentral height
guard and a Lagrange padding argument. No conclusion of an interval
is made from a partial local capture.

In the source, IDs encode the base row and two shape cells; the same
chart, integer grid, axis direction, row partition and support must be
used in search and replay. The bound driver checks the virtual ID
integer range, ratio-grid convention and shape/depth bounds; the
binding wrapper hashes all inputs and the complete captured file.
Do not mix files with different partitions or modes or claim a closed
table from local replay alone. A final certificate must also prove
donor-target closure and the physical root; none of these exploratory
checkpoints does so.

## 2. Root-specific denominator-shape support

The finite invariant outer support algorithm in shape_reach.cpp does
not assume that the full chart shape hull is reached. Subdivide
each state hull into a fine rational grid. Initialize the cells meeting
the exact physical root shapes, then traverse every ordinary digit
and permitted zero-digit restriction, marking all intersecting
destination cells under the exact reciprocal formula. The process
terminates because the grid is finite. Every rooted admissible past
shape belongs to its resulting union of closed cells, by induction on
the number of moves. The coarse output uses the union of the fine
bins in each aligned coarse bin.

The independent Fraction checker verifies containment of the seeds and
the exact image of every maximal active run under every ordinary or
zero-digit transition, as well as projection to the coarse grid.
This proves forward invariance, not BFS minimality. At a boundary
one can select an incident active fine cell containing the physical
shape; checked cells cover its union.

In the short-21123 example the 8,192-cell-per-state fine support
contains 50,803 cells across 42 states, and the 64-bin projection
contains 1,290 of 2,688 bins. Independent verification tests
16,418 transition images. Not every active cell is physically reached.
The separate shape-key audit verifies 19,375 one-step grid images
and 4,684 composed endpoint tests on this chart, plus 38,750 and
9,418 on the mixed BA chart.

## 3. Search strategy and the independent fixture

The search driver uses a lazy finite outer sample at a fixed shape
and ratio permitted by the abstract row. At depth 3, union the outward
rounded hulls of all legal finite-cylinder pairs. If a normalized
height atom is not contained in that finite **outer** union at even
one sample parameter, it cannot be a uniform inner row at that
parameter. This is an obstruction to that uniform chart cell, not
a spectral gap and not necessarily an obstruction at the actual
root. The program caches this candidate pruning and works in a
sparse, rooted virtual table. It can prioritize proved and demanded
donors before broad candidates; failures remove atoms only
from that candidate, not from either spectrum.

The frozen fixture is one independently replayable **partial** search
on the short-21123 chart. The literal arms 111111 / 1231 bind to base
row 26371, atom 81; the wider-arm denominator shape is in cell 2 of
the four-cell shape grid, the narrower arm is unrefined. The previous
[short-language guard](../2026-12-25-short-hazel-guards/README.md)
is separate from these covering computations. The root is conditional.

The 512-pop run recorded 271 nonoverlapping local blocks, 4,248
normalized virtual atoms, and 13,912 unmet donor atoms. The independent
C++ fixed-only replay uses **only recorded donor runs**, integer
cross-multiplication for overlap of exact child shape images and a
separate atomwise row-intersection implementation. All 271 blocks
pass, for 4,248 accepted atoms. The independent Fraction midpoint
sample checks 690 excluded atoms across 68 virtual rows. The greatest
closed core is empty; hence not even this candidate atom is proved.
A donorless fixture and an incompatible axis mode are rejected.

The OR-of-AND diagnostic extracts the greatest closed set from a
collection of separately accepted local proof blocks. Several overlapping
proofs of an atom can be alternatives. Start with the union of target
atoms; remove any block having a donor outside the retained atoms,
and remove a target atom only once its last live supporting block
is gone. The monotone decreasing iteration is exact: every closed
subfamily remains in every intermediate union, and the fixed point
is supported by live blocks. The extractor does not prove local
geometry. A positive core would still require replay on the same
bound chart and a verified root. The independent simultaneous
fixed-point comparison covers 256 exhaustive abstract graphs,
300 random graphs and three alternative-proof controls.

## Replay

From this directory:

    bash replay.sh

The script reconstructs the pinned chart from the existing language
source, checks the frozen HSP1 fixture, exact midpoint exclusions,
independent core extraction and denominator-shape support. It tests
two negative local controls. The discovery generator and wrapper
are included to make future experiments reproducible. The generated
library verifier cannot be run as a legacy base-row executable.
No upper-layer interval or figure is changed.

Optional shape-key cross-check with both actual chart languages:

    work=$(mktemp -d)
    python3 -BS ../2026-12-26-mixed-short-guards/generate.py "$work" > "$work/generation.jsonl"
    python3 -BS check-shape-key.py "$work/short21123/chart" "$work/mixedBA/chart" | diff -u shape-key.json -
