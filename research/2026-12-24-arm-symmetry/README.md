# Arm-exchange quotient without doubling triangular chart cells

24 December 2026 JST. This is a representation/search change
for the earlier shape-conditioned inverse- and ordinary-donor
chart. **No new spectral interval, (H), endpoint, or spectral gap.**
The earlier prospective symmetry suggestion used four sectors in
each rectangular cell; here two triangles suffice. The exact
verifier and mirror controls are included.

## Algebra

With normalized past-shapes rho,sigma, orientation eps, form

    H = (A, 1-q; eps*q, z-eps*A)

from the same normalized additive equation as the previous chart.
Exchange the two arms and replace H by eps H^T. The resulting
form is exactly the form for (sigma,rho,1-q,eps*z,eps), since
A_new = eps A follows by substitution in the physical coefficient
relation. For a move L,R with signs e,f, write eps' = eps e f
for the child sign. The swapped move is R,L, and its transformed
form is eps (L^T H R)^T. Its signed denominator is

    f eps (C' + eps' B') = e (B' + eps' C').

Thus positivity, the child transformation, monotonicity, shape
updates and admissibility all commute with the exchange. The
graph and all raw shape bins are the same objects on the two
arms, exchanged along with their state indices. A legal
nontrivial move remains nontrivial. No zero-digit loop is
introduced.

## Mesh invariant under exchange

The q,z chart uses symmetric cuts. In lattice coordinates the
involution sends X to Q-X and Y to Y (eps=+1) or Z-Y (eps=-1).
The grid has even Q, so no coarse q-bin is fixed.

* For eps=-1 it is a half-turn of the lattice; retain the rising
  diagonal in every rectangle; triangle labels 0 and 1 exchange.
* For eps=+1 it is a horizontal reflection. Use the rising
  diagonal when the left state index is smaller than the right
  state index, or when they coincide and q-bin < Q/2. Use the
  falling diagonal otherwise. The paired reflected rectangle
  has exactly the opposite diagonal, and triangle labels are
  preserved.

Either way, each rectangle is still partitioned into exactly
two closed triangles, with exchanged triangles coinciding
precisely. Four-way subdivision at edge midpoints commutes
with any affine reflection/rotation; child indices transform
by the induced vertex permutation, which is recomputed
exactly at every node. This is an involution on all
state/shape-bin/triangle/tree-leaf keys, with no fixed leaf
because of the even q-grid. Store just the smaller key of
each pair. A child capture checks membership of the canonical
representative while preserving the actual geometric domain
during intersection tests. The whole-mask verifier expands
the canonical mask, checks each pair's exact geometry,
then verifies each canonical row on the expanded mask.
The mirrored row follows from the algebra above. Every
canonical row must be represented exactly once; the expanded
mask must be a disjoint-prefix tree under the old shape-mask
rules. Both ordinary and inverse-region proofs fit this scheme.

In the supplied actual X40 heuristic 24×192 sampling candidate
with 11,750,477 rectangular cells, the intersection with its
reflection retains 11,747,276 (only 3,201 removed); with two
shape bins per state this means 93,978,208 expanded
coarse/shape/triangle atoms or exactly 46,989,104 canonical
representatives. These are **candidate** counts, not accepted
rows or a controlled runtime saving. Choosing a symmetric
subset of the floating candidate does not constitute a
necessary elimination. The mathematical reduction is exact
for any symmetric admitted mask with the stated mesh, and
optimizes the search representation, not the spectrum.

## Replays

A synthetic affine control discovered a 20-row canonical
closed mask. Its 40-row expansion is genuinely closed under
the stipulated toy maps. The exact verifier checks all 20
canonical rows, and the separate explicit mirrored-row
mode reconstructs all 20 mirror certificates (40 total
image checks, 226 intersections). Deleting a canonical row
causes rejection. This is not a CF spectrum result.

For actual X40, a deterministic sample of the first complete
16,384-pop symmetric candidate checkpoint (15,961 retained
local rows, including 45 inverse local rows) includes 12
ordinary rows from an eligible population of 15,811 and all
four eligible inverse rows (limits 100 dependency leaves
and 16 ordinary image leaves / 24 inverse polygons). Every
one of the sixteen rows and its **explicit mirror** passes
exact local checks: ordinary mirror swaps the two donors
and shape partition indices and recomputes dyadic node
permutation; inverse mirror swaps shape piece bins, child
triangle and its chosen separating edge, and both donors.
The exact verifier independently validates every resulting
child image and inverse union. The actual sample binding
is stored in sym-local-sample.json including checkpoint SHA
637de59eb47d70c1bf0b5cd0ddb29e195b09e379bac602aae724d48a017cc5c7.
These are local isolated proof rows, **not an accepted
whole actual X40 table**. The graph is separately audited
under the existing 9-ban X language and shape invariance
checks.

Run bash replay.sh (standard Python3, assertions enabled).
For a future actual complete canonical mask, use
symmetry_exact.py graph mask.sym.closed ordinary.proof inverse
and independently audit the graph, background cap,
physical root and transfer. The C++ floating search is
hybrid_sym.cpp with sym_geometry.inc and sym_invfrag.inc;
compile g++ -std=c++17 -O3 hybrid_sym.cpp -o hybrid_sym.
Symmetric checkpoints use HSYM2, deliberately distinct
from the former HSHP1/HSHP2 masks.
