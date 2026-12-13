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
