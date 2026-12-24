# Dynamic band search: symmetry, donor reuse, run library, positivity margin

24 December 2026 JST. Supplemental to the dynamic inverse q-cut band
method. No new spectral interval or actual closed CF table.
The whole-mask positive control here is **synthetic affine** only.

The dynamic band sweep caches a successful row's selected donor
rectangles and inverse z intervals. At the next synchronous pruning
round, first require each cached child rectangle still wholly present
in the current mask; if the surviving stored donor intervals cover
all retained parent bands, reuse them without searching all moves
again. Otherwise redo the dynamic q-cut search. A smaller parent
mask cannot invalidate a valid retained donor interval, and cache
data enter only search (the exact checker recomputes all geometry).
Precompute contiguous common z runs for each child state pair/sign
and integer q span by intersecting row bitsets; this replaces repeated
per-donor bitset scans. On a symmetric chart, intersect the initial
floating mask with its arm-exchange reflection, prove one q-slab row
per orbit, and reflect both mask and donor rectangles to obtain the
other row. This changes the exploratory input, not a necessary
elimination. The exact band checker accepts the expanded full mask
and verifies every interval explicitly, including reflected rows.

Previously a move's signed denominator was required positive over
an entire height segment before chart clipping. Instead intersect
the parent region with the affine inequality
D >= 10^(-10) max |D(x,y)| at each of the four normalized chart corners,
using the scale bound separately for each shape corner's form.
The positive relative margin is invariant under positive form scaling,
and hence remains valid when exact rational matrices differ from
the normalized floating matrices by such scaling. The exact
checker recomputes the margin half-planes, not floating endpoints.
Every accepted denominator is strictly positive. This allows donor
regions from moves valid over only a portion of a parent row.

In the supplied affine toy the symmetric dynamic sweep retained
40 of 80 rectangular cells after its first round. The second round
reused both canonical q-slab rows without new searches and the
exact full-mask checker verified 40 cells, four active (expanded)
q-slab rows and 12 inverse intervals. Removing one selected inverse
interval is rejected due to uncovered parent band. The toy's graph
is deliberately not a CF language, and no transfer claim is made.

Run bash replay.sh for the exact whole-mask and negative control.
For the floating reproduction compile band_fast_sym.cpp with
g++ -O3 -std=c++17 and run:
    ./band_fast_sym toy.graph toy.mask 20 4 regenerated
Then process regenerated.rect and regenerated.band.proof with
band_exact.py --affine-toy. A positive continued-fraction mask
would still require full checker replay, separate exact graph
audit, physical root and transfer proof.
