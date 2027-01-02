# 2 January 2027: correlated geometry and rooted histories

This is work on the conditional branch-19 proof, not a newly verified
spectral interval. The latest fully replayed Lean left endpoint remains
4.3118997824499431300111733. The ordinary row 1095431 is still open.

The following kernel-checked lemmas are independent of the large data
replay. All three files use only the standard foundational axioms
`propext`, `Classical.choice`, and `Quot.sound`.

* [HazelCommonSource19](source/HazelCommonSource19.lean): compare two
  coordinates in a common source cylinder using the exact width
  formula (and the already certified Bernstein enclosure). Couple the
  weights of two normalized knots into three signed same-source
  differences rather than bounding four endpoints independently.
* [HazelCommonAxis19](source/HazelCommonAxis19.lean): specialize that
  comparison to the actual certified quadratic Hazel chart and legal
  descendant words, including reflected normalized knots.
* [HazelSeedDecode19](source/HazelSeedDecode19.lean): a finite prefix
  over digits 1,2,3 and its terminal entrance seed (8/13 or 10/13) are
  uniquely determined by the exact shape. The seed exclusion is an
  unbounded inductive proof over the finite word, not a search to a
  fixed depth.

The actual remaining ordinary leaf is not closed merely by improving
the adjacent-band comparison. Further selected-safety replay is
ongoing; separate numerical experiments are not Lean acceptance
receipts.

## A simpler parallel route: the R13 closed cover

Main commit `fc8143eede3e27fb2d71e0b3e89b61877dc0e6da` contains
the independently checked R13 auxiliary-hull frozen table
([numerical proof](https://github.com/K-Yamada-2002/Berstein/tree/fc8143eede3e27fb2d71e0b3e89b61877dc0e6da/research/2026-12-28-r13-closed)),
including the ternary-root bridge to the earlier Lean numerical
interval. Unlike branch 19, R13 has a literal 13-ban sublanguage and
ordinary closed coverage; it does not require the 19-rank special
mark/protection procedure for local closure.

* [HazelAuxGraphR13](source/HazelAuxGraphR13.lean) verifies the
  actual 56-state refinement map into the 42 old Hazel states.
  Every permitted positive transition maps to the correct old edge;
  every zero restriction maps to an old restriction, and each exact
  forward shape stays in the finer new box.
* [HazelAuxDonorR13](source/HazelAuxDonorR13.lean) specializes the
  old exact real geometry to this graph. The new sparse/full supply
  row lookup and actual successor state are **not** mapped away.
  `check_aux_tree_sound` gives the semantics of a closed R13 tree.
* [HazelAuxLiftR13](source/HazelAuxLiftR13.lean) proves that checked
  donors and trees remain accepted when the supply table is enlarged
  (keeping the parent need unchanged), justifying sparse replay.
* [HazelConditionedRatio19](source/HazelConditionedRatio19.lean)
  proves the inverse parent-ratio enclosure used by R13's stronger
  conditioned projection. The entire conditioned donor checker is
  not yet formalized.
* [HazelCommonLink19](source/HazelCommonLink19.lean) proves
  correlated adjacency of two moving bands and pointwise coverage by
  a chain. [HazelRootIdentity19](source/HazelRootIdentity19.lean)
  shows that a rooted physical shape determines the full finite
  history, so two exact rooted shapes and the current states
  determine the physical width ratio.

**Actual replay:** all eight R13 root rows (seven original roots and
the ternary bridge) passed the ordinary local Lean checker, including
all 1,493 retained height atoms, 12 boxes and 220 donations. No donation
was rejected; no conditioned donor was needed for these recorded
root trees. This is only the full local closure of those eight rows,
not closure of all 2,627,968 rows or verification of all noncentral
guards. It does not change the globally accepted Lean interval.

Exact inputs from R13 at the main commit above:
- auxiliary chart SHA256 `b4f60fddd2d8a1025c641bebc621a8418e8fb5dc806cc6b3cd06e220c0aacc5c`
- map SHA256 `6744cc1384d38280cacc092c996bd88e7317d697696be656cb6369a05f5cb129`
- frozen compressed mask SHA256 `c933fe267178304b8153b7d993528af666cfa51e665986c115a6b0f322d65b55`
- exact decompressed mask SHA256 `3a2dcb1528e362fafa0f4057c33f26e8331d7a9bbaa1a7d35e214bb5d0e0fb15`

The [eight-root replay receipt](receipts/r13-eight-roots.lean.log),
[trace](receipts/r13-eight-roots.trace),
[sparse supply](receipts/r13-eight-roots.sparse), and
[hash receipt](receipts/r13-eight-roots.sparse.json) pin the exact
289 source rows that were consulted. The sparse extraction scans the
byte-authenticated full mask in row order and includes the complete
original parent row and every queried new child-bin row. The Lean
checker does not trust the C++ search, which only emits proposed
donations. To reproduce the local verification, with the earlier
Hazel Lean modules and this source directory in LEAN_PATH:
```
lean --run source/HazelAuxRootReplayR13.lean \
  receipts/r13-eight-roots.sparse receipts/r13-eight-roots.trace
```
The two emitters and sparse extraction script are in tools/.

### Ordinary prefix replay and infinite-path seam

The [cached checker](source/HazelAuxCachedR13.lean) is proved
equal to the pure checker; its cache key uses the *mapped old*
axis and actual source shape box. On the exact first 1,000 new
rows, all recorded ordinary donations were accepted. The
[per-row aggregate](receipts/r13-0-1000.aggregate.json) records
904 complete local closures (170,401 atoms) and 96 incomplete rows.
The numerical engine also used conditioned donations on those
rows, not yet present in this ordinary-only proof trace. The raw
trace, sparse supply, exact per-row log and missing-row conditioned
proposals have archive SHA256
`eeb2f8fd247e7f51656520fb51c0228ffe40c310347dba1ab7f49c1f88d52a9b`;
member hashes are saved in the receipt.

[HazelAuxLandingR13](source/HazelAuxLandingR13.lean) establishes
canonical auxiliary landing and the exact successor semantics.
[HazelAuxClosureR13](source/HazelAuxClosureR13.lean) proves that a
complete family of ordinary local certificates yields an infinite
path of admissible R13 rows, via legal R13 moves. This is not yet
the spectral-membership theorem: actual infinite continued fractions
and the noncentral guard and glue arguments remain to be bound.

[HazelAuxPadR13](source/HazelAuxPadR13.lean) proves that every finite
legal R13 word can be appended by a two-digit pad and thirteen
twos while remaining legal. The 52 proper-prefix contexts were
kernel-checked; the proof handles arbitrary word length using
the longest suffix argument. This is an exact seam lemma, not the
full gluing proof.
