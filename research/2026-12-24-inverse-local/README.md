# Natural inverse-region union on an actual shape-conditioned candidate

24 December 2026 JST, based on main `5aaf16351a3c661e103a6278c2b1597583d5cc92`.
**No new spectral interval, no (H), endpoint, true spectral gap, or proof
of method impossibility.** This package proves a strict **local** gain
relative to a specified finite dyadic convex-image test, on an actual
previously failed Short13 chart cell, and provides a reusable hybrid
whole-mask verifier. Candidate closure experiments are separate.

## 1. Inverse regions rather than deeper midpoint triangles

Retain the projective $(q,z)$ chart, exact graph and shape-bin update
from the earlier [clock polygons](../2026-12-24-clock-polygons/README.md)
and [shape-conditioned masks](../2026-12-24-shape-conditioned-polygons/README.md).
For a fixed parent shape subrectangle and legal pair of moves,
split raw shapes at exact preimages of child bins as before. For each
such piece and each of its four normalized shape corners, write the
child grid coordinates as $(X/D,Y/D)$, with affine rational forms
$X,Y,D$ in the parent grid coordinates. Require $D>0$ at all
parent-triangle vertices; positivity holds throughout. Clearing the
positive physical denominator (as in the prior multi-affine lemma)
makes the four-corner interpolation exact.

Let $U$ be a missing child triangle with an oriented edge giving an
interior half-plane $aX/D+bY/D+c\ge0$. On the parent region where
the *opposite* inequality
$$
  -aX-bY-cD\ge0
$$
holds for all four shape corners of that piece, the convex image hull
cannot meet the interior of $U$. Clip the parent region by the four
half-planes. Other choices of edge may yield other valid regions.
Intersect with all child chart bounds. Iterate over missing triangles,
branching into available exterior-edge choices, possibly discarding
regions for efficiency. This is a sufficient, not necessary, filter:
some disjoint convex images need separating axes that are not edges
of the missing triangle. A proposed retained region is a rational
convex polygon. The exact verifier **recomputes** the polygon from
the recorded affine half-plane constraints, and checks directly
that its full convex image hull in every child-shape preimage piece
lies in the supplied child mask. Thus no assumption about the
completeness of C++'s trial hole list, SAT, floating clipping, or
chosen edge constraints enters soundness. In particular, the search
is free to exploit image-hull separations by other axes when no
extra clipping is needed; the exact image test is authoritative.

Different such polygons may use different moves. Exact rational
polygon subtraction tests whether their union covers the parent
triangle. Closed coverage includes boundaries: if no positive-area
piece remains, any missing point would have a relatively open
neighborhood disjoint from a finite union of closed polygons,
which meets the parent interior in positive area. Repeat for each
chosen parent raw-shape subrectangle. Unlike midpoint refinement,
this does not demand a uniform move on every leaf crossing a
non-dyadic availability boundary. If *every* row of the *same*
finite admitted state/shape/triangle mask is accepted, the previous
finite closure / infinite descent theorem applies unchanged.
A physical root, background bound and transfer hypothesis are still
separate obligations for a real spectral theorem.

The new checker [inverse_fragment_check.py](inverse_fragment_check.py)
recomputes all geometry and exact union coverage. The
[hybrid full-mask checker](hybrid_exact.py) accepts ordinary
midpoint-tree rows and inverse-region rows in one finite mask,
requiring every admitted row exactly once. It independently
validates every child image, not only a recorded dependency list.
A synthetic affine toy of 80 accepted rows, 79 ordinary and one
inverse, 80 child-shape pieces and 486 intersections is replayed.
Deleting the one inverse row rejects. This toy is **not a
continued-fraction/spectral result**.

## 2. Strict gain on a natural Short13 failed row

Fixed earlier candidate archive `candidate-low-transfer-2026-12-24.tar.zst`,
SHA256 `2593885de47d1ebd34a2c7d5188cf8fbf7a9bacd4b18a6e496548100a9b22492`.
The restored `candidate/shape18.state` (HSHP1) has 85,431 retained
local proofs, 21,482 adaptive split cells and 4,462 terminal-dead
leaves. SHA256
`c2a46ae15c8e9e53bc0f62bcec4c5b19c0a773ab10fddcf8080d5f55b04b6d67`.
Its graph has SHA
`6ecb2b7de4cbd7337ad004eed46234f7b7ca2144046e7fb2fa4d01baa8c095da`.
The previous raw-language and exact hull/past-box invariance
conditions are replayed via `trie_audit.py`.

Use the natural parent key `73133651975`:
state pair 9,17, positive sign, q-bin 16, z-bin 215, coarse triangle 1,
raw-shape bin pair 1,0, adaptive triangle node 7; grid 48×384,
$q_{min}=.025$, $|z|_{max}=.995$, two bins per state. The parent
was rejected in the previous search; it was not constructed by
choosing artificial child-image polygons. It was selected from the
old dead/split pool with a fixed random seed, after successful
floating inverse-fragment candidate search. The actual positive
receipt `one-natural.inverse` contains 10 donor regions, 47
exterior-edge constraints and 21 distinct active child leaves.
All 10 rational polygons and every shape-conditioned image are
checked, and their union covers the entire parent triangle and
shape rectangle. Removing the last polygon is rejected due to
an explicit uncovered parent union.

Now use the **same** fixed graph, parent and actual full frozen mask.
Within parent shape subrectangle (0,0) of the 2×2 equal raw-shape
partition, take the depth-5 midpoint child node 1636 (base-4
tree encoding). Exhaust all 25 choices of left move and 20 choices
of right move, including an identity on either arm and excluding
both identities: exactly 499 ordered pairs. The exact audit uses
no width-ratio heuristic, menu pruning, donor cap or premature
budget exit. For each pair it recomputes exact child-bin preimages,
all image vertices, positive denominators and the actual frozen
adaptive leaf availability; 453 fall outside the chart or fail
positivity / image acceptance, and 46 meet an unavailable child
triangle in positive area. No pair passes. A depth-5 uniform-donor
midpoint rule therefore cannot cover this subrectangle; any
less-refined triangle containing the bad leaf cannot pass either
(the image-hull containment condition is monotone on subdomains).
The 1×1 shape partition is stronger than the 2×2 test, so it also
cannot pass. The failed leaf is a *finite-depth* obstruction only;
other masks, moves, shape partitions or still finer dyadic leaves
are not excluded. See [full exact audit](one-natural.full-audit.json),
including the 46 missing child IDs. No existence of an infinite-depth
seam or gap is asserted.

The same strict comparison is independently replayable without
the large checkpoint: the 21 actual child leaves define a compact
submask, the inverse proof still covers the whole parent, and
the identical 499-pair failure count occurs against that submask.
This extracted mask is not a closure and its children are not
asserted to be individually proved. The compact and original-mask
comparisons are explicitly distinct. For the latter, pass the
pinned checkpoint to the replay script. The compressed archive is
not needed for the compact comparison.

More strongly, [the exact queried sparse projection](one-natural.projection.json)
records every actually accessed base-mask byte (67), split-membership
query (68) and dead-membership query (21), including both positive and
negative answers and ancestor tests of the original adaptive candidate.
The [projection replay](inverse_projection.py) runs precisely the full
candidate-mask audit again using these values, with **no default** for
an absent query. It requires every recorded query to have been consumed,
checks the identical full result and binds the graph, proof and original
HSHP1 source SHA256. This 10 KB projection reproduces the 499-pair
failure against the original candidate's actual queried portion; unlike
the 21-leaf compact comparison it has not shrunk the mask logically.
An independently run extraction from the original checkpoint must
match the projection bytes exactly. Deleting a query from the projection
causes rejection. The extraction step, not the sparse replay alone,
authenticates its correspondence to the original large input.


## 3. Other local trials

A seeded 3,000-row sample from old dead/split leaves, using the
same frozen candidate and finite floating search options, found
0 passes under the original depth-2 dyadic search, 260 inverse-union
candidate rescues. This is a **floating candidate** count only.
The first twelve saved inverse-local receipts (included, not a
blind sample) all passed exact rational region/union checks,
including nontrivial shape-bin preimage subdivisions. They are
isolated local rows, not an accepted whole table. The 21-leaf
example above additionally binds the original checkpoint and
exhausts the previous rule at a deeper depth exactly. The
hybrid search code can also resume the previous state and
optimistically re-admit previously killed terminal leaves if an
inverse-fragment certificate is found; this changes the explored
candidate state, without any inference from rejected/dead leaves.

## Replay

`bash replay.sh` runs the compact strict comparison, negative
polygon mutation, 12 local row checks, exact graph audit, and
mixed whole-mask affine toy/omission mutation (standard Python).
For reproducibility of the original frozen-mask extraction also
run `bash replay.sh /path/to/shape18.state` (exact SHA above).
The C++ floating generator `hybrid_demand.cpp` plus `invfrag.inc`
is intentionally outside the proof trust boundary. Compile with
`g++ -std=c++17 -O3 hybrid_demand.cpp -o hybrid_demand` and do not
disable assertions. Future positive real masks must be accompanied
by ordinary and inverse receipts and processed by `hybrid_exact.py`.
