# 2026-12-24 afternoon: exploratory run, not a proof certificate

Verified structural results are in merged PRs #114 and #115: compact SFT safe-language enlargement by switching modes and adding paired excursions, continuous-ratio outer support, exact restricted-family gap and common point at 4.27089370677588…, and improved local capture / polygon coverage. Those public packages have replay scripts, fixed receipts, and a shared method ledger.

This draft records the unclosed search, without updating the interval record or figures. The connected common-spectrum interval is unchanged at [4.311899782449943131, 4.52].

## Hazel

13-ban successor product using the earlier 11-ban outer envelopes, 53 states, W419, D208, proof subdivision S16 and depth8. Root 73299 [90,91] remains a **candidate** for the inward height band [4.3118897775739005337…,4.3119053552693258174…]. The exact physical root and guard are already independently checked in #114; finite legality and outer support are not closure.

The root demand graph uses tentative proof blocks. After a sufficient-test failure it may delete a chart atom, invalidating dependents; after each batch it garbage-collects blocks that are not needed by the root. We added dependency-aware donor preference and then rewiring: try to reprove a block with only currently locally proved donor atoms, retaining old capture if unsuccessful. All retained targets remain identical; a positive final closure would require the ordinary independent fixed-table verifier.

A broad FIFO snapshot at 262k had 61,904 pending rows and 1,149,818 missing distinct demanded atoms. The capped reroute snapshot after 370,541 pops had 13,054 pending rows and 514,785 missing distinct demanded atoms; the unresolved donors were more concentrated (missing atom incidence counted with multiplicity increased from 8,867,773 to 9,886,583). Exact local geometric support alone is not proof of uniform closed coverage. The conservative dependency-core extraction still had zero surviving blocks. Heuristic deletions are not necessary exclusions. There is no interval extension.

The follow-up uses the same fixed geometry and old proof kernel with a larger rewiring budget and fair dependency-priority scheduling; see extended.cpp. Source is preserved for exploration, not a finalized checker.

## Other branches

- Island: the new 11-local 15-ban language (exact cap unchanged) gives alternate guarded 1132233/1222213 entrance. Root 380480:124 survived the independently replayed outer filters. 48,145 pops, 851,765 locally proved atoms, 29,142 pending. No closed interval.
- Wave: new nine-local 13-ban switching graph at 524,288 pops, 2,719,362 locally proved atoms, 53,539 pending. Captured dependency core empty. Two new compact 19-ban excursions are verified safe but unclosed.
- Short13 lower-transfer: shape-conditioned candidate 131,072 pops/85,431 local proofs; reselection restricted to its own locally proved donor set declines 85,431→5,951→97→0. This is only a finite diagnostic of the chosen candidate graph, not an impossibility theorem for (H).

All unclosed states remain exploratory. This draft does not claim a global gap, new interval, Lean theorem, or new exact endpoint.

The 12 largest pending rows of the reroute-final snapshot were probed with three selected shape/ratio samples and five selected demanded atoms per row. All 180 depth-12 checks completed: 737,460 rational point samples were inside the finite cylinder outer supports. This is exploratory finite evidence (no independent exclusion triggered); neither uniform support across all shapes nor a true interval is inferred.

Positive control: a known Bud certificate root was resumed from 261 live blocks; four captures were rewired using the current locally proved mask, and discovery finished with 89,848 atoms (versus 90,395 for the earlier mincapture run). The independent existing fixed-table verifier replayed 5,281 cells, 11,369 intervals, 89,848 atoms, 390,761 donors, zero failures. This is a pre-existing interval control, not a new interval or a general claim that rewire improves every table.

After matched restart controls were merged in PR #116, we tested a distinct proved-only saturation pass: certify pending target atoms only using the currently locally accepted donor mask and admit the successful captures before any broader candidate fallback; do not delete a failed atom. Iterate to a local fixed point, then resume discovery.

Frozen-graph diagnosis from the 370,541-pop Hazel snapshot: 514,785 missing distinct atoms across 13,054 rows. The top 60 samples all pass the unmodified shape subdivision 16 using the locally accepted donors alone. Exhaustive one-atom tests on the frozen active mask gave 508,955 local successes and 5,830 failures. Repeating with accepted atoms added leaves 5,553 residual atoms. Allowing the full wanted mask still leaves 5,031 failures (the original arithmetic kernel gives identical flags for all 5,553). Refinement to S32 with depth8 alone rescues 48 of the 5,031, S64 rescues 73; depth9 at S16 rescues 397 and depth10 rescues 532. These finite sufficient-test failures are not necessary exclusions. The complete original four-shard replay of the full wanted mask checked 42,629,828 atoms and fails 4,037 rows, so there is no closed table or interval.

Positive controls with the same 3,000-pop seeds as #116:
- Bud: no rewiring/saturation 89,881 atoms; rewiring alone 86,827; saturation alone 85,217; both 84,305.
- Petal: 63,881; 58,407; 60,775; 59,502.
All four newly generated tables pass the original independent verifier with zero failures. Improvement is not universal over the rewiring-only variant. No new interval.
