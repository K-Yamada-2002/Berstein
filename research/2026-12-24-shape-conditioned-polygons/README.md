# Adaptive and shape-conditioned projective covers: exact local supplement

24 December 2026. Based on the preceding verified return-clock and correlated
projective-image package. **No new interval, (H), endpoint, gap, or Short13
language change.** The actual Short13 tests here are exact local one-step
certificates on a fixed, nonclosed input. The complete positive controls
are a synthetic affine two-branch toy, not a spectral theorem.

## Adaptive child triangles

For any finite collection of admitted closed triangles in the projective
$(q,z)$ chart, subdivision at the three edge midpoints preserves their
union. In the search, if a coarse cell fails, permit its four children to be
admitted independently, instead of eliminating the entire cell. This
gives a prefix-free finite tree of admitted leaves. When checking the
exact convex image hull of a parent piece, descend every child triangle
whose interior meets the image interior. Require every touched terminal
leaf to be admitted. Since the hull has positive area and the triangles
have finitely many edges, this covers a dense subset of the image hull,
thus the whole closed hull. The previous finite closure theorem is
unchanged: the generalization concerns how one represents the finite
admitted union, not how infinite continued fractions are constructed.

**Actual Short13 local example:** the fixed 18-return one-state graph and
original frozen triangulated candidate are included as
`subset18only.graph`, `tri18-r0-1.mask`. Retain the two parent triangles
of q-bin 7/z-bin 54, sign −, with the same single move (left identity,
right digit `2`) across the whole independent shape rectangle. Their
images touch 10 coarse child triangles, but only 28 of their 40
quarter-triangles. Eight coarse donors are partial (not all four
quarters are needed). Keeping the same region but allowing only whole
coarse triangles fails the local check. This does not compare against
other choices of donor, prove this parent belongs to a closed mask,
or exclude closure at the coarse level with a larger admitted region.

## Preserve child past-shape information

The previous mask used one common q,z set for all possible shapes in the
state. Choosing donors based on parent shape subrectangles did not
remember the child shape of the selected transition. We instead let the
admitted mask depend on both **state and raw past-shape bin**. For a
word matrix $(a,b;c,d)$, the past shape updates by
$
r'=(ar+c)/(br+d).
$
The raw shape enclosure and positivity of denominators are supplied by
the separately checked graph. The map is strictly monotone on it; its
inverse is $(c-dr')/(br'-a)$. Thus for a fixed legal move, partition the
parent shape rectangle by the exact inverse images of the child bin
boundaries along each independent arm. Nondegenerate preimage pieces
cover the closed shape interval; adjacent pieces include their common
endpoint. For a singleton shape choose any containing child bin.
After normalization, each preimage piece remains an independent
shape rectangle. The already-proved multi-affine positive-denominator
projective image-hull lemma applies separately to each piece, now
requiring the child q,z hull to be in the corresponding child's mask.
Strict monotonicity of the physical zero is checked only on the actual
parent shape bin. The finite closure proof applies to this augmented
configuration space, since the actual next shape belongs to the admitted
child bin. A complete closure is still necessary, as is a realizable
physical starting shape and width ratio admitting the required open
neighborhood before deriving (H).

For the same actual Short13 parent and move, these exact numbers measure
the total number of fixed fine child triangles needed to cover the
images **over the reached shape-bin pairs**:

| shape bins per state | triangular subdivisions | common mask per reached shape pair | conditioned masks (total) |
|---:|---:|---:|---:|
| 4 | 2 | 264 | 251 |
| 8 | 4 | 8,464 | 7,572 |

For K=8 there are sixteen reached child shape-bin pairs. The common
mask consists of 529 fine triangles for each pair. The conditioned
case uses 7572 total (−10.54%). In the K=4 case the separate generic
exact checker replays 32 parent shape-bin/triangle rows with exactly
251 admitted child leaves and 1608 positive-area child intersections.
Deleting one touched leaf causes rejection.

These counts refer only to the fixed local donor and this specific
grid/refinement. They are not estimates of global search cost or
claims that shape conditioning alone produces a spectral interval.

## Reproduction and trust boundary

Run `bash replay.sh` (Python stdlib, no optimization flag that disables
assertions). The exact algorithms use rational arithmetic. In addition to
the generic convex-hull checker, `independent_conditioned_audit.py`
independently reconstructs the local `2` transformation and the raw
shape inverse for this example, and counts positive-area intersections
by rational Sutherland–Hodgman polygon clipping, not the checker's
separating-axis test. It imports neither generic checker nor the local
certificate generator. Its adaptive and shape-conditioned counts
agree exactly with the other implementation.

The complete toy mask comprises 20 original coarse triangles refined into
80 accepted leaves. Both the adaptive and shape-conditioned checkers
accept the whole table (486 child intersections); removing a needed
adaptive leaf is rejected. The first toy's raw shape is a singleton.
A second synthetic affine toy has raw shape interval [0,.001],
two bins, and branch maps x↦.6x and x↦.6x+.4 on [0,1].
Starting in the high shape bin yields a complete shape-conditioned mask
of **1,145** triangles, **1,818** child shape-preimage pieces, and **13,295**
positive-area child intersections. Since preimage pieces exceed leaf
images, this exercises nontrivial splitting in the whole-table replay,
not just the degenerate shape or actual Short13 local tests. Removing one
needed conditioned leaf from this complete toy is also rejected. Both toy
maps' raw shape updates preserve [0,.001]. These toys are not actual
continued-fraction systems.

The generic checker accepts graph structure and matrices, not an entire
symbolic-language or spectral deduction. For any future actual candidate,
independently audit its exact graph legality, hull and shape invariance,
noncentral cap and physical starting configuration. Floating search
output, large candidate checkpoints and experimental source are kept
outside this verified supplement.
