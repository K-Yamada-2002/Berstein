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

## A real obstruction in the abstract local model, not in the physical history

After the moving-pair improvement the ordinary row exposed a deeper
obstruction. At the **exact** abstract point

- left shape `332551774525/1099511627776`;
- right shape `1659347696097177/4503599627370496`;
- width ratio `31695133043/137438953472`;

an optimistic outer census over every legal local hand of length at most
eight on each arm has no safe donor covering the selected normalized
height. The independent C++ 52-bit outward check and an exact Python
Fraction calculation directly from the quadratic chart both agree.
The latter enumerated 16,661 left and 16,715 right choices (278,488,614
nontrivial pairs), narrowed to 11,478 potentially relevant rectangles
and 79 possible landing bins after exact terminal and ratio restrictions.
It checked the original table, fired flags and the exact joint bank.
The two touching donor bands have an actual **finite-model outer hole**
of width at least about 5.36e-13; the exact outward bounds are in
[the Fraction receipt](receipts/rooted/ordinary-hole-Fraction.json).
This is *not* a gap of the classical spectra.

In fact the right shape lies strictly in `(7/19,31/84)`. Its finite
continued fraction begins 0;2,1,2,2,97. No reverse finite word over
1,2,3 has a value in that gap. [HazelReachableShape19](source/HazelReachableShape19.lean)
proves this from a 202-box finite outer envelope, retaining every short
terminal word, not just infinite extensions.

[HazelRootedShape19](source/HazelRootedShape19.lean) proves a stronger
rooted invariant: every physical prefix extends one of the two actual
entrance words. Accordingly both shape parameters are generated by
ternary Möbius extensions of the exact seeds 8/13 and 10/13, always in
[5/19,4/5]. The checked recursive outer exclusion keeps both possible
finite terminal values at every depth. It proves that the rooted
ready predicate is preserved by actual chosen moves, including
canonical swaps, and supplies a total selector from *rooted* normal
coverage rather than coverage of a physically impossible box.

[HazelRootedCover19](source/HazelRootedCover19.lean) gives the sound
mixed tree checker with unreachable boxes, and connects it to rooted
normal coverage. The [actual local replay](receipts/rooted/rooted-local-replay.log)
accepts the full specified closed box containing the obstruction using the
unreachable-box rule. It is not a donor on that box: the premise is
impossible. The old rows retain their full/live or moving-pair
witnesses. The full ordinary row remains open, with further unresolved
boxes near other shape-domain edges.

Reproduce the local rooted check:
```
lean --run source/HazelRootedLocalReplay19.lean rows chart flags bank-plus8.txt \
  receipts/rooted/ordinary-rooted-hole.trace receipts/rooted/ordinary-rooted-hole.req \
  268435456 1048576 local
```
The check is based on the exact fixed chart and original row/flag bank,
not the untrusted emitter's floating or fixed point decision. All 141
nonsuperseded previous custom olean hashes in the independent 31
December dependency list matched the actual import path;
[comparison](receipts/rooted/dependency-compare.json).

## Rank 5: complete geometry, one remaining safe row

All **766,884 / 766,884** exact rank-5 geometric witnesses have now
passed the native Lean checker. Of the 111,884 new rows, 110,715 were
clear, 715 bank-protected, and 454 required replacement local donors.
The 46 outstanding old rows were also considered. Both repair batches
accepted **499** full-target replacements (284 + 215). The exact
combined selected safety count is **766,883 / 766,884**, comprising
766,882 full-target and one live-target witness. The only unresolved row
is 1118416. See the [aggregate](receipts/rank5/rank05-jan1-aggregate.json),
[per-batch exact receipts](receipts/rank5/receipt-index.json), and
[geometry replay](receipts/rank5/geometry-batches.log).

Three disjoint requested protection roots (736337,204; 1356404,14;
1371322,10) passed Lean's native joint-protection checker, encompassing
350 recursive trees, 16,320 boxes and 62,343 donors. This has **not** yet
closed the last rank-5 row: five other root jobs remain unresolved, and
no full replacement or bank transport is credited for it. The bank used
for previous/new accepted normal witnesses remains pinned.

A durable replay checkpoint stores every new compressed geometry trace,
ID partition, safety audit, repair trace and log, with complete member
hashes. Combined archive SHA256:
`38d5785f159648fa0ad511cfcc03a916e2cd9a3ee6a720fe9896756cb8a23506`.
The raw traces are reproducible using the pinned original row and
first-band files, batch emitter and native checker; no acceptance
credit is based only on an archive digest.
