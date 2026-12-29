# Exact arm-dimension bracket at 4.1

Scoped independent review of the pressure part of owner PR #152,
pinned at cc464af683090c17b986caa100a1ce412f16be89
(research/2026-12-29-efficiency). The other translation-return
counting/lattice claims of that source are not adopted here.

Let d(t) be the Hausdorff dimension of the fractional arms of X_t,
the bilateral Perron-height sublevel. The already audited strict
415-ban inner language lies inside X_4.1 and X_4.1 lies inside the
1,159-necessary-ban language. The guard files, original polynomial
pressure implementation and independent residual arithmetic are
byte-identical to main.

The new calculation trims the finite suffix graphs to viable
bilateral paths, and then minimizes the deterministic future-language
partition by refining the tuple of three successor classes (missing
edges distinct). Every allowed finite word from a quotient vertex
lifts from any representative there, by induction on its length.
The words and their CF weights are unchanged; counting paths rather
than distinct words changes pressure sums by at most the number of
vertices. Thus the quotient preserves the one-sided dimension.
The positive polynomial test and separately rounded residual test
apply on the invariant CF domain as in
[the prior proof](../2026-12-28-rational-variation/bounds.md).

| Language | Trimmed states | Quotient states / edges | Strict pressure bound |
| --- | ---: | ---: | --- |
| inner | 2302 | 1163 / 2681 | dimension > .65089408 |
| necessary | 10582 | 6503 / 14904 | dimension < .65089529 |

Consequently

    0.65089408 < d(4.1) < 0.65089529.

The separately established marked fiber bracket
0.24449384479379 < δ < 0.24449384479380 and the
[sharp variation theorem](../../theory/verified/sharp-pressure-410.md)
then imply

    1.0572943152062 < P = 2d(4.1)−δ < 1.05729673520621.

This is also the exponent in the [verified common tangent theorem](../../theory/verified/2026-12-29-ceiling-tangent/README.md).
It is an exact pressure enclosure, not an estimate from plotting
d(t) and not proof of any new interval or absence of nearby gaps.

To replay from checkout root:

    (cd research/2026-12-25-fiber-410 && python3 -BS audit_guards.py .)
    PYTHONHASHSEED=107 python3 -BS research/2026-12-29-410-pressure/pressure.py

The guard replay and source pressure receipt are archived here.

The independent clean-checkout replay regenerated the full pressure
receipt byte-for-byte (SHA256
efd03512caefa2a5ad2c1bf454dd43b20820a850ab3913b46dd4a7bcd0ca2ac4);
both exact residual implementations passed. The measured elapsed
time was 153.649 seconds; no author CPU limit was imposed.
