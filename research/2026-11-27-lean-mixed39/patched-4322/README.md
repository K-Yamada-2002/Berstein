# Patch-level verification checkpoint (2026-12-08)

This is an additive private #40 record. Historical 4.32.1 receipts are
retained; new executions here use Lean 4.32.2, commit
`f3b06c705e6c85f5314019d5d3baab0fec5b580c`, with Mathlib v4.32.2,
`905b95818eb32af7874a58b427f50c1711a5e96c`. The official Linux distribution
SHA-256 is `5f2069e6f5db73780f374ccb49ce8ea649aa20a0cebf0116816744c999ce72aa`.
The original upstream checkout and data are read-only.

- The #46 atlas checks all 60 ratio caches, 604 periodic labels, and the
  actual physical entry. Changing a word, a common tag, or a required
  root bit was rejected. A freshly compiled native executable ran the
  existing memoized check on #46 geometry 1352 (281 cells, 6,831 rows);
  deleting the required successor bit (1355, bin index 4, type 1) was
  rejected for the same unchanged tape, as for the interpreted Lean
  checker. The memo equality theorem has no new axioms.
- For the ternary 33 bridge, `RealRowFromNormalizedDen` cancels a common
  positive normalization from the two anchor continuants and builds a
  `RealRow` without a fixed finite enclosure of the arbitrary scale.
  The actual length-four graph and mask passed checks for all 19 seed
  addresses and both band knots of each seed; each of the 19 individual
  bit erasures was rejected. This checks the actual wide bands, not a
  substitution of atomic intervals.
- The arithmetic formula array has 229 expressions (the common scale
  and 76 triples). The expression table from the pinned seed sources
  is structurally equal to a separate construction from the actual base
  and tail continuants. Under the exact endpoint inputs, the expressions
  give the displacement, affine denominator factor and leading
  normalized denominator. Combining the latter two gives precisely the
  right-hand side of `whole_den`, for every scale parameter. The Lean
  audit projects only the original data definitions and algebraic
  semantics into a small standalone module (no changes to those
  definitions); it does not re-prove the whole preceding annulus.
  Instantiating this in the actual real-row chain and proving the
  resulting full interval are still separate tasks.

## Reproduce the added parts

In the matching patched #40 environment add `RealRowFromNormalizedDen.lean`
to the already-built overlay and compile it with `lean -DautoImplicit=false`.
Run `python3 emit-annulus-addresses.py` and
`python3 emit-annulus-formula-view.py` (optionally pass the path to the
unchanged `ternary-annulus` source folder). Then run
`lean --run AnnulusAddresses.lean GRAPH.dat MASK.bin` against the pinned
length-four inputs and `lean AnnulusFormulaAudit.lean`.
`check-annulus-formulas.py` is an independent syntax comparison of the
same unaltered arrays. A clean run processes the actual expanded source
and rejects missing seed bits. The kernel still does not reduce an
entire closure table; compiled acceptance is a separate receipt.

## Completed patched bridge replay

The subsequent five-family run and its actual entrance checks are in [bridge-replay.md](bridge-replay.md). The five separate results are joined by `PatchedSpine.lean`; read the trust boundary there before quoting the closed interval. The 33-insertion thread remains distinct.
