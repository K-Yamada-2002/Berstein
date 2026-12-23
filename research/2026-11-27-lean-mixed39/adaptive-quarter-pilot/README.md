# Lean pilot: one genuine adaptive-bin row

This covers geometry 0, parent bin −102, atom 28 of the adaptive-bin
certificate first used in [PR #66](https://github.com/K-Yamada-2002/Berstein/pull/66).
Pinned integrated numerical input:
[`2f55605`](https://github.com/K-Yamada-2002/Berstein/tree/2f55605b49905f87ae8c56c715b756746de44a31/research/2026-12-12-adaptive-bins).
**It is one row, not a Lean proof of the interval down to 4.3571194…,
and not a verification of the later 4.3438920… extension.**

## What is checked

- `AdaptiveQuarter`: the quarter powers are exact positive real powers
  of the fourth root of 509/500. Fourth-power rational comparisons
  justify each dyadic cut. Each closed piece uses its own chain,
  including its two endpoints. Derivative-factor inequalities put
  the child ratio in the union of consecutive **original** bins, where
  every required child bit has been checked. The chain argument selects
  a donor for every real target point, even if successive frontier
  endpoints are not increasing. It uses the finite first crossing.
- `AdaptiveSample`: four chains (3, 8, 7, 4 hops) from the actual input
  are checked with `decide +kernel`. Mutations reject an omitted
  quarter, a falsified cut, missing child bits and a bad final overlap.
  The numerical unsplit negative witness is replayed separately:
  all 5,719 common-bin donor runs miss the same small segment in
  the sampled box. No Lean claim is made about that unsplit census.
- `AdaptiveTransport` reuses the upstream exact rational interval
  arithmetic and proves the common-shape endpoint bound for
  `(1+r*a)/(1+r*x)`, then the actual difference formula and the
  weighted difference bound. `AdaptiveTransportData` verifies
  27 distinct instantiations of that bound, used 52 times across
  the two sides of the chains. A rational replay without preserving
  common shape in numerator and denominator cannot recover these
  52 exported lower bounds.
- `AdaptiveState0.sample_state0` assembles the real row theorem.
  It assumes the shape and tail boxes, and the derivative enclosures
  for the chosen transitions. It does **not** assume that the target
  atom is covered or assume the 52 transport inequalities. The
  output names a donor and a child bin and proves the required bits
  of its supplied mask word. File parsing/graph state identity,
  the source of the shape/tail/derivative boxes and authenticating
  the whole bit table are not Lean propositions proved here.
  The separate read-only replay authenticates each emitted
  transition and mask word against the fixed numerical input.
  Remaining steps include portability to 8/16 pieces and equal
  multiplier tags, all-row closure, and the spectral realization.

## Reproduce

From this draft's checkout, with its pinned upstream submodule, Lean
4.32.1 and the Mathlib v4.32.1 cache:

```sh
bash verify-lean.sh /path/to/upstream /path/to/cached-lake-project /path/to/lean
bash replay-witness.sh /path/to/checkout-with-2f55605
```

`verification.txt` records the toolchain and kernel axiom audit:
only `propext`, `Classical.choice`, and `Quot.sound`.
The shell replay regenerates the numerical state graph and verifies
the graph and bitmap hashes. It regenerates the exact witness and the
two generated Lean files; floating-point search in the exporter may
only propose paths, not accept proofs. It is not called by Lean.

## Generalized grid and chart checker (2026-12-14)

`AdaptiveGrid.row_sound` now covers an arbitrary contiguous list of closed
pieces and separates the subdivision grid from the finite chart dimensions.
It produces a donor covering the target, an original child bin containing the
transported ratio, and the requisite bits in that bin. The exact positive
grid root has a proved integer power equal to the original pitch. The
equal-positive-multiplier alternative has a separate kernel lemma
`sameMultiplier_sound`; interpreting the actual equality tags and routing
them through the full row checker are still separate.

The existing `verify-lean.sh` generates eighths and sixteenths of the
same authentic #66 sample (geometry 0, bin −102, atom 28), by reusing the
pinned quarter-row chains. Only the dyadic ratio and shift cuts are
regenerated with exact rational arithmetic; none of the transport
coefficients, derivative boxes, or mask words is changed. All 24 pieces
pass in the kernel. The conditional real-row theorems `row8_real` and
`row16_real` reuse the quarter witness’s 52 transport inequalities instead
of assuming the overlap checks. Removing an interior piece from either row, repeating
a piece, moving an outward cut inward, removing a child mask, and supplying
an out-of-chart geometry are all rejected by kernel reduction.

This is not a fresh search or independent replay of the #66 table, nor a new
Lean interval. The whole table has not been authenticated in Lean. The row
theorem still needs the chart-to-word identities, semantic tail and
derivative bounds, and interpretation of mask bits. The whole-interval
proof still needs those global inputs, every adopted row, and the spectral
realization. See `grid-verification.txt` for the kernel replay.

## Exact chart and derivative replay (2026-12-15)

The shape invariant uses the unrounded rational 56-state chart.
The kernel checks all 144 digit transitions and seven admitted
literal seeds; in particular it checks a literal path into state
zero. The finite label check validates next digit, longest forbidden
prefix suffix, parity and recent digits for all represented states.
Rounding both shape endpoints outward to 48 bits *before* feeding the
chart into itself still fails on edges 3 → 4 and 6 → 9; the displayed
rounded bounds are only used after passing through the exact invariant.
The independent, integer/rational `replay-chart.mjs --check`
reconstructs the chart and binds the declared move and extremal
tail identifiers to the existing witness. This binding script is
a replay, not part of the Lean kernel proof.

The kernel now computes the interval enclosures for the 13 nontrivial
extremal tail IDs, using 52 literal digits and a residual in
`[1/4,4/5]`. It computes the eight actual move multipliers, including
the identity, from their integer Möbius matrices. The general
positive fractional enclosure theorem is reused unchanged from the
pinned upstream `FractionalLinear.lean`. The recorded child
destination and matrix match each of the 22 hops. Negative controls
reject the two rounded edges, a collapsed chart state, a wrong tail
prefix, a too-tight multiplier, and a wrong child label.

`physical_sample_row` combines those results for geometry 0, bin
−102, atom 28, with no assumed overlap, shape box, tail box, or
derivative box beyond its stated chart-path and literal-prefix
hypotheses. It is still **one row**, conditional on interpreting the
binary certificate as those physical chart paths and tails, and it
uses the existing supplied child-mask bits. It does not prove the
geometric meaning of every compiled graph record, the invariant for
arbitrary binary certificate rows, global closure, or the infinite
Perron realization. The original shape hypotheses on the separate
eighth/sixteenth refinements were not restated here. The noncentral
guard and padding are not part of this row theorem.

Use the existing `verify-lean.sh` invocation (also requires Node.js).
See [the clean build log](chart-verification.txt) for the pinned
toolchain, kernel checks and axiom list.

## Literal-prefix and packed-mask refinement (2026-12-16)

The same real adaptive row now has a checked, explicitly nonempty local
example. `AdaptiveVerifiedRow.actual_adaptive_row` covers every point in
atom 28 for a literal left/right prefix pair in geometry 0, at its actual
anchor-derivative ratio (~0.1631431, strictly inside bin −102). The two
prefixes share the seed `11111` and append `3211111` / `311121111`.
`exampleRow_nonempty` checks that its endpoints are strictly ordered.
This is a normalized local coverage result, not a new spectral interval
or a claim that this pair is one of #66's 19 entrance roots.

* `AdaptiveInfiniteTails` uses the pinned upstream `value` (limit of
  convergents). Actual infinite ternary tails have a common residual
  enclosure [1/4, 4/5]; 52-digit checks for the stated periodic tails no
  longer have to be assumed by the caller.
* `AdaptiveLiteralPath` relates each digit of a checked chart path to
  the shape of its actual continuant matrix. `AdaptiveAnchors` proves
  equality of infinite streams by checking an initial segment and a
  complete common period after both preperiods, not by assuming that
  near-equal finite approximations are equal. All 22 hops pass all
  anchor checks. `AdaptiveRealizedHop` relates the multiplier to the
  squared quotient of the two continuant denominators.
* `AdaptiveGreedy`, `AdaptiveExtrema` and `AdaptiveCylinderExtrema`
  verify graph-relative extrema: the two state-0 tails and both ends
  of all eight distinct moves used by this row. The infinite greedy
  comparison follows from the reversed ordering at the first
  differing digit, tracked through a finite lasso. A lasso cut
  after extra full periods allows the chart state to settle without
  changing the infinite digit stream.
* `AdaptiveMaskData` contains 14 distinct eight-byte excerpts from the
  3,888,640-byte packed file, corresponding to 36 reads. Extraction
  checks the SHA-256 of the frozen #66 file; `AdaptivePackedMasks`
  verifies offset, reciprocal side swap, little-endian decoding and
  matches each mask used by the row. The independent numerical replay
  still matches the graph, witness and transport data. Mutating byte
  order or an anchor phase fails in Lean.

Still outside the kernel: SHA-256/raw-file sourcing, completeness of
the checked graph relative to the full forbidden-word language,
coverage/closure of the entire table, uniform shrinking at all steps,
central-position guards and padding, and Perron/Lagrange conclusion for
the new interval. Next, reuse the graph-relative extrema checker beyond
geometry 0 and try closure on stratified rows
(contrasting ordinary and spine cases) instead of enlarging this pilot
with more variants of the same row. No changes to main or to upstream.


## Dec 17: language, another actual row, and shrinkage

See [more-rows.md](more-rows.md) for the two-way forbidden-word binding,
nonempty g517 equal-anchor step, g175 spine admission, and conditional
actual cylinder contraction. The full repeated table and spectral
conclusion are not covered yet.

## Dec 20: independent periodic tails and a Hazel witness

[All-position periodic tape replay](periodic-tape.md) checks one phase
cycle per side, proves rejection of a high mark outside the central
strip, and proves that the exact Hazel background is a Markov value.
This checks one witness, not the Hazel table or any new interval.

## Dec 21: exact Hazel point in L and a smaller Bud target

[The sparse Hazel witness](hazel-sparse.md) now proves membership in
the ternary Perron set and in the classical Lagrange spectrum, in
addition to the previous Markov proof. It is still one point.

[The Bud replay without zero-digit moves](bud-positive-steps.md)
reduces the next closure task to steps that always grow the total
number of digits. The Lean corner lemma checks the inward weighted
projection in isolation, not the fixed table.
