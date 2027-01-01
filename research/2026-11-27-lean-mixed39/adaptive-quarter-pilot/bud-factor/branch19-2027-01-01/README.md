# Branch-19: exact endpoint refinement and moving-band overlap (1 January, draft)

The already verified interval and numerical registry are unchanged. This
continues PR #118, using the pinned original #127/#138 row chart, all 106,158
flags, and the previously accepted 4,495-entry protection bank. The last
ordinary row 1095431 is still not accepted in full.

## Structural improvement

The previous local geometry checker treated each selected child band's
inward endpoints independently across a closed parameter box. Two moving
bands can cover a fixed parent interval even if those separate inward
intervals fail to overlap. The two possible continuations both depend on
the **same** physical width ratio. The new test compares the two moving
endpoints at the same value of that ratio. For an inequality
`(u+r*v)/(1+r) ≤ (U+r*V)/(1+r)`, with nonnegative r, it suffices to
check the numerator difference at both ends of the ratio interval. This
is a sufficient test; no sampling of intermediate ratios is trusted.

- [HazelFineAxis19](source/HazelFineAxis19.lean) uses the already defined
  algebraic endpoints and their checked radical enclosures instead of the
  original 40-bit outward endpoint boxes. The true chart, shape domain,
  row table, and real realizations do not change. All 42 pairs are kernel
  checked. [HazelFineDonor19](source/HazelFineDonor19.lean) proves the
  refined geometric donor soundness.
- [HazelFineHybrid19](source/HazelFineHybrid19.lean) admits either the old
  or the refined exact rational geometry, retaining every rank,
  terminal, flag and whole-atom protection test.
- [HazelMovingGeom19](source/HazelMovingGeom19.lean) proves actual
  admissible-band realization, conditional on membership of its moving
  interval. [HazelMovingPair19](source/HazelMovingPair19.lean) proves
  `pair_check_sound` with uniform overlap and the two outer endpoint
  inequalities, plus all original admissibility and safety checks.
- [HazelMixedCover19](source/HazelMixedCover19.lean) proves the mixed
  single/pair tree checker implies `FullHybridGood`, transports an
  unmonitored row across the actual rank masks, and connects mixed
  ordinary witnesses to `LiveNormalCoverage`, the hypothesis of the
  existing complete conditional interval theorem. Rank coverage remains
  unchanged. Old accepted full/live witnesses remain valid.

All these theorem proofs have been elaborated with the pinned Lean and
Mathlib; the printed axiom lists contain only standard axioms. No new
axioms or admitted lemmas were added.

## Actual local replay

At ordinary row 1095431, a previously failed tiny leaf passes the finer
checker ([one donor, one box](receipts/fine/fine-pilot.lean.log)). The
next problematic box uses the two hands
`13211311 | 1323123` and `13221331 | 133211`. The exact checked same-ratio
overlap lower bounds at the two ratio endpoints are approximately
9.76e-13 and 4.25e-12 in normalized parent coordinates. The independent
fixed inward intervals have a positive gap of approximately 2.36e-13
under the fine exact interval evaluation. The pair checker accepted
the entire specified local closed parameter box and target; a mutation
of the second donor's adopted band was rejected. The exact rational
numbers are in [the executed Lean receipt](receipts/fine/moving-replay.log).
The result is local, not the whole row or an interval extension. Even
deeper current full-row requests reach another unresolved local box.

Reproduce the exact local checks in the existing pinned overlay:
```
lean --run source/HazelFineLocalReplay19.lean rows chart flags bank-plus8.txt \
  receipts/fine/ordinary-pilot.trace receipts/fine/ordinary-pilot.req 1048576 16384
lean --run source/HazelMovingLocalReplay19.lean rows chart flags bank-plus8.txt \
  receipts/fine/ordinary-moving.req 16777216 65536
```
The first execution uses a single donor; the second checks the exact
parameter domain, ordered selected pair, both row-band and flag/protection
conditions, and the common-ratio overlap. Both execute the proved
checkers, not a kernel reduction of the whole input table. See
[inputs and source pins](receipts/fine/pins.json).
