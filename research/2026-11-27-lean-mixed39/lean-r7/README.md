# R7 Lean validation of the released interval

This is a **draft**, for the already released R7 piece
`[4.373476835167, 4.37363719]` from #48 and the radius-20 repair in #49.
It does not extend the numerical interval, find an endpoint of the
connected component containing 4.52, or revise the main atlas.

## Mathematical statements and trust boundary

- `Berstein.GuardCases.r7_guard_kernel` proves acceptance of all 41 radius-20
  cases from the original guard strings: the bulk and every nonzero
  position within radius 20. Local arithmetic and parsing are checked in
  the kernel, with no new axioms. Far tails are not assumed to avoid a
  word across the mark. The W13 companion now has its own
  kernel-derived receipts, documented in [W13.md](W13.md).
- `R7CrossingWitness` constructs a concrete arm-wise legal rooted stream
  with a noncentral 3 at position −18. Its inward tail exceeds the old
  bound; the corrected guard still bounds its local value. This is a
  counterexample to the old bound, not to the claimed interval.
- `Berstein.R7Point.point_verified` proves actual membership of the point from
  the two outward words `11133(2)∞` and `12132(2)∞`. It is about
  4.373596350143389 and already lies in the known R7 interval.
  `R7PointExact.exact_radical` identifies it as
  `(148667 + 294√2)/34087` (positive square root).
  This is an unconditional single-point theorem, not an interval theorem.
- `R7Entry.one_step_of_release` checks the entire physical entrance and
  all 26 consecutively accepted root atoms (geometry 2067, exponent −3).
  Three actual children cover one refinement, uniformly in the exact
  values inside their dyadic endpoint boxes. The checks include the
  legal prefixes, ratio boxes and selected bitmap rows. Their identities
  as extracted slices of the fixed file are checked by the reproducible
  extractor, and their arithmetic by the kernel. Removing a child,
  clearing a child bit, or corrupting its ratio or prefix is rejected.
- `Berstein.R7Receipt.sound` is the single-Boolean interface. Its underlying theorem
  `R7Assemble.r7_interval_of_mixed_checks` proves that acceptance of the
  actual atlas, physical entry, ratio caches and **every** successor
  geometry implies the R7 inclusion. There are no additional analytic
  premises: legal arbitrarily long prefixes and an exact target imply
  actual infinite words; the all-position guard and the splice then
  give the Markov and one-sided ternary Perron conclusions. The
  soundness theorem is phrased with the one-sided Perron formulation.
  [The classical Lagrange bridge](CLASSICAL.md) now connects it to the
  Diophantine-approximation definition in Lean.
  `TernaryMarkovReceipt.r7_sound` also records explicitly that the
  actual Markov witness uses only digits 1, 2, 3.
- The larger table is **accepted by execution, where reported**, not
  reduced as a whole in the kernel. The formal implication above is
  kernel-checked. Do not infer a new acceptance receipt from the old
  C++ verifier, from the direct first step, or from a proper subset of
  replayed geometries. See `verification.json` for the executed scope.

## What changed relative to the pinned Lean and numerical methods

The pinned upstream Lean proof uses a hardwired five-state `31313`-avoiding
language and the corresponding quadratic field. The new code retains its
proved rational interval checker, positive-mass transport, merged-band
and ratio-bin logic. It changes only the interpretation of a checked row:

1. `SuffixTransport` describes arbitrary finite collections of forbidden
   words by the longest relevant suffix. Accepted transitions preserve
   legality across the join with the complete prefix. `PeriodicLabels`
   checks actual endpoint identities by finite comparison of eventually
   periodic digit streams; the enclosures use exactly the same `J` as
   the numerical generator. Endpoint streams need not themselves avoid
   the new palindrome in the split product.
2. `ActualShape`, `TagPolynomial` and `SemanticAtlas` check fine shape
   boxes, actual derivative bounds and the equal-tag shortcut. A tag
   either denotes an exact integer denominator or a root of an integer
   quadratic on a specified strict side of its vertex, so equal tags
   really mean equal derivative factors. The R7 inputs have 604 distinct
   periodic labels, 29,784 raw label uses, 62 single-tail states and
   21,604 active single-tail transitions including the empty extensions.
3. `PrefixPath` uses continuant growth and the bounded ratio to force
   both prefix lengths to infinity; it does not assume alternating
   choices or extrema of the smaller forbidden-word language.
4. `SparseGraph` computes only those rational endpoint differences
   required by a witness, instead of allocating every pair of raw labels.
   `SparseGrouped` reuses #40's verified grouping to share a witness
   between parent atoms. Grouping and proof-tape export are proposers:
   missing parent atoms, invalid comparisons and missing child bits
   still fail the Lean checks.

`AtlasIO` regenerates the exact semantic input, checks the full atlas
and independently checks every ratio cache. It binds the physical entrance to the released raw endpoint boxes,
geometry, bin and bitmap. It rejects a changed transition word, a
wrong common tag and a cleared entrance bit. The split frame and
quadratic invariants are supplied by accepted Boolean operations, not
postulated from external executable output.

## Replay

From a repository with the pinned main snapshot, initialize the read-only
`verify-freiman-constant` submodule. Use Lean 4.32.1
`f054605aea4b840552cca2e725580bffd1e1b704` and Mathlib
`520045ab14e26149ee970e2e617ca04b09bde5d6`.
Python 3 with NumPy, Node, and a C++17 compiler are used to regenerate
the fixed graph and propose compact witnesses. For the small root replay:

```sh
bash research/2026-11-27-lean-mixed39/lean-r7/verify-r7-lean.sh
```

The optional two arguments select a half-open geometry range; use
disjoint shards to cover `[0,3844)`, or set `R7_JOBS=1…8` to split the requested range.
The default runs the root geometry
2067. Run ungrouped comparisons with `R7_UNGROUPED=1` if useful.
`LEAN_PROJECT_ROOT` may select an already prepared copy of the pinned
Lean submodule, and `R7_WORKDIR` preserves generated inputs and proofs.
The compiler uses a smaller import overlay with the same pinned upstream
declaration bodies; this does not change any upstream files.

The proof no longer relies on an unformalized claim that passing the
numerical table produces real continued fractions. The semantic atlas,
physical entrance, all ratio caches, and all 3,844 geometries
(2,428,141 adopted rows) of the same frozen R7 graph were accepted by
executing the Lean checker. See `verification.json` for hashes, independent
row accounting and proof/execution boundaries. The neighboring [W13 replay](W13.md) separately accepts all 6,787,597
rows of that certificate. These replays do not cover the remainder of
the connected component containing 4.52.
