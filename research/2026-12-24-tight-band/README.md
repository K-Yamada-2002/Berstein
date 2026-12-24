# Tight inverse-band donor rectangles

24 December 2026 JST. Same dynamic inverse q-cut band search, exact
whole-language X36 graph and fixed local comparison. No new spectral
interval, (H), endpoint, gap or whole actual closed candidate.

After selecting a donor interval as part of a greedy cover of a parent
z run, only a subinterval may actually be needed in the resulting
cover. Recompute the image at the q-slab endpoints and all shape
corners over just this used subinterval. Shrink the original donor
rectangle to the smallest containing integer q,z grid rectangle
(up to conservative rounding), clipped within the originally checked
rectangle. The exact inverse-interval checker recomputes the available
region for the new smaller target rectangle and verifies the entire
parent cover. The floating selected subinterval and its image
bounds are not trusted. This reduces the demand for unrelated
child cells, and may increase reuse/closed dependency cores when
other cells in the mask are removed. It need not reduce computation
time or prove any complete actual table.

On the *same actual* dynamic comparison g=1, q-bin7 of the frozen X36
mask (source SHA25a969209ae164d6ced816bf09ebc440c634770ff1680dbeb8be9932ff74c2f2),
both 9-interval proofs cover exactly all 124 original parent cells
under the full independent raw-shape box. The previous donor
rectangles use 434 distinct child grid cells; the tightened ones
use 285, a 34.3% reduction. Summing the areas of the rectangles
gives the same counts here because these particular targets do not
overlap in state-pair/sign/q,z. The exact local proof is replayed
with the source-pinned queried-row projections. This is a local
dependency reduction, not evidence that any child mask is closed.

The same updated search extracts the previously described
synthetic affine 40-cell whole band core and it passes exact
whole-mask replay with 12 inverse intervals. No CF theorem.

Run bash replay.sh using the sibling dynamic-band and
band-fast-control packages (or set DYN_DIR/FAST_DIR).
The exact checker is unchanged from the prior inverse band
method. The floating source is band_core_tight.cpp for a
whole candidate and band_dynamic_tight_local.cpp for the
isolated comparison.
