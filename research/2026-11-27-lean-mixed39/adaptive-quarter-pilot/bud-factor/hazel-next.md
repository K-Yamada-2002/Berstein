# Hazel port reconnaissance (2026-12-22)

No new interval is asserted by this pilot.

- The pinned main Hazel chart has 42 states (34 ordinary and 8
  restricted), 419 width-ratio bins, 208 height cells, 1,478,232 rows
  and 9,517,118 nonempty row intervals. The known full C++ replay
  traverses 617,323,516 nodes. A direct expansion of every proof tree
  into a single Lean array would be a bad next step. Aim to stream
  rows/leaf donor proofs or first extract a smaller closed subtable for
  the desired left region; prove sufficiency of the extracted
  dependencies, not simply sample rows.
- The exact greedy endpoint cycles of all 34 ordinary states are
  rotations of 1113 (discriminant 165) or 1323 (discriminant 1440,
  giving sqrt(10)). The 8 partial extrema come from one-step
  images of ordinary extrema. Thus the exact algebraic field work
  can reuse the Bud strategy, with sqrt(165) replacing sqrt(1495).
  Parameterize the 15/16/36/7200 chart constants and the ratio bound
  1/3 (Hazel's lower ratio exceeds 1/12). The geometry, width factor,
  normalized projection, physical growth, root/entry arithmetic and
  classical approximation arguments already have their analogue here.
- The finite guard is not the bottleneck: a radius-20 generator using
  the same exact rational recurrence as guard-tree-reference.cjs
  terminated at every one of the 807 original continuation entries,
  using their original rounded entry thresholds with a 1e-11 inward
  adjustment, and canonical root order. Total 377,700 tree symbols
  (33,087 cases). All three initial-root profiles terminated as well
  at the inward height 4.311899782451. These are generator results,
  not yet Lean replay of the Hazel entry manifest or a closure proof.
- Existing Pad20's single-digit pad followed by 13 twos fails at
  eight of Hazel's 37 legal suffix states. The finite guard's shortest
  paths with a two-separator can require two pad digits, complicating
  splice indexing. Instead, a separator of **13 threes** admits one
  pad digit on each side for every state. The existing block lengths
  and marks can therefore be retained.
- `HazelPadPilot.lean` formally proves the 37-state pad table,
  chooses the longest actual suffix, and proves `one_side` and
  `seam` for arbitrary legal words. Standard axioms only.
  Compile it after the existing `GuardPad20` module with the
  same Lean/Mathlib imports. This is an abstract seam proof, not
  a proof of noncentral height, nor a full one-sided splice yet.
  Adapt the fixed-length splice to the new pad and 3 separator,
  preferably parameterizing its data instead of copying the proof.

Preserve distinction between chart closure, entrance arithmetic,
guard receipts, one-sided construction, and the final classical L
theorem. The new proof pipeline is ready on Bud; Hazel's major
remaining bottleneck is the much larger closed-cover verification.

## 2026-12-23 follow-up

The full **conditional** Hazel certificate-to-spectrum theorem, 810
actual entrance/guard checks, 788 actual entrance row proofs, and the
streaming batch acceptance theorem are now built. The full large
table remains a runtime obligation. See
[the port and exact replay record](hazel-port-2026-12-23.md).
