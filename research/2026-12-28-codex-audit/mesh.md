# Independent replay and mathematical review of the finite-mesh theorem

Scope: owner-submitted [PR #152](https://github.com/K-Yamada-2002/Berstein/pull/152), fixed head 1c682d82749c0498c274cea23d71f9a8bb4a432a, against main b922bc5e1be9303d075ba8d838f1e4eaf8cde0d9. Other claims in the draft are not certified by this note.

## Full replay, exact matches

Linux GCC 14.2, Python standard library, assertions enabled. Rebuilt the input graphs, all finite mesh levels, and every projected advance from scratch using the original code. Compared the complete output to the committed receipts.

| Replay | Windows | Advances | SHA-256 of original C++ stdout | Result |
| --- | ---: | ---: | --- | --- |
| verify.py --only fine | 78 | 61,308,926 | 113f3cd5f13d1e89508a4527bd4cacb37e7842ac0438e76c978f774bddd9ad38 | exact match |
| verify.py --only one | 6 | 3,142,479 | bdaca5f078ef44de5bbd74c50168a9061ef75467c892317b647acbb952757a82 | exact match |
| shell.py | 110 | 34,597,219 | 1c4e62c8d86fdfb898794bfdae6bc5c93e97bd245cd63535cd264369bed6e43e | exact match |
| new bridge.py | 1 | 645 | see bridge.json | exact new window |

Measured fine CPU 16m57s (wall 17m54s), one CPU 2m22s (wall 2m53s), shell CPU 5m36s (wall 6m44s), new bridge CPU 1m59s (wall 2m23s), on concurrent workloads. The original three full receipts were completely regenerated. The new bridge was separately built from the same input, its exact outward endpoints and all intermediate table-level rows compared to the fixed one receipt, and its complete integer output saved as a new receipt.

    e=research/2026-12-28-mesh
    python3 -BS "$e/verify.py" --only fine
    python3 -BS "$e/verify.py" --only one
    python3 -BS "$e/shell.py"
    python3 -BS "$e/bridge.py" | diff -u "$e/bridge.json" -

## Removing the dependency on the new rank extension

The original owner proof stopped its finite mesh at 4.311783, overlapping a new claimed zero-error interval in the same PR. We added the exact closed rational window **[4.311783,4.311802]** to the unchanged one-ban input and verifier, at the same inverse tolerance 20,000,000,000,001. The new run reaches grid coordinate 378101186968995582, strictly beyond its outward upper endpoint 378101183896567770 in units of 2^-58 (lower 378095707519420886). All 645 advances came from an already checked guarded entry, with 63,494 visits. The earlier verified four-word interval on main starts at 4.311801590503168319, strictly below 4.311802. Hence the full distance/width theorem and the shell theorem require **no new rank/history theorem**. Positive error does not prove absence of gaps.

## Mathematical and implementation review

- Height and splice guards: literal suffix products check all newly completed banned words; every exceptional central 3 in finite stems uses either a free-tail upper bound or the exact same-tail comparison. The latter follows from writing X=3+x, T=3+t, so the two competing heights have identical numerator a+cX+bT+dXT and denominators c+dT,b+dX. The computed lower margin is on b-c+d(x-t). For tails beyond the stem, the fixed short legal-window upper bound is strictly below the lowest target minus the tolerance. Padding checks and uniform contraction prove both classical ternary memberships, not just formal tail sums.
- Exact width and shape: reviewed the normalized Möbius identity and positive-denominator width formula. The independent Python audit encloses extrema by 100 outward iterations, checks width quadratics at endpoints and interior stationary points, and independently folds digit matrices for every move. The dyadic input thresholds for gain and bridge length are rounded down by integer powers.
- Finite chain induction in combine.hpp: a directed finite sequence of actual infinite-tail sums has first point at most an upper-left bound, last at least a lower-right bound, and all forward differences at most twice the error. Concatenation is allowed only with a certified upper bound on the next start minus the previous end. Under a legal substitution a gain j is permitted only by the upper product of width ratios; the child has strictly smaller generation, so no circular induction is used. For child ratio ranges straddling one both axis orders are considered, and full closed-range inclusion is checked by cross-products. The common child-band endpoint envelopes use the bound on the actual difference for the appropriate sign and ratio endpoint, and grow only one-sided error; over-limit records are discarded. Nominal sorting and cutoffs only remove proposals. The ring includes every referenced generation.
- Actual-height projection in project.hpp: matrices have determinant ±1 with bounded integer entries; the physical endpoints, shape correction and normalization are rounded in the required direction, independently of approximate traversal heuristics. An attempted row checks the actual ratio interval fits one bin and the upper product of widths lies within the exact squared tolerance threshold. The computed left endpoint is rounded upward before subtracting the inward collar, and the right endpoint downward before adding it. Every accepted step strictly increases the covered coordinate; the driver checks complete outward windows and exact overlap. The simple two-endpoint collar is sound when the enclosing hull is no longer than twice the collar.
- Shell: the conjugacy formula for repeated digit 1 is exact. The rational enclosure at 38 digits contains every later ratio; the parameter derivative bound controls transport, and the two-sided parity intervals overlap at consecutive scales. All 110 individual guarded windows replayed; the center is realized directly by an isolated central 3 with all-1 tails, and the outer part uses the absolute mesh distance bound. Infinite scales are covered by a uniform parameter box, not numerical extrapolation.

These checks combine independent exact input/geometry calculations, source/formula review, and independent full execution of the **same** finite-chain and projection checker, plus a new extra window. They are not a wholesale independent reimplementation of that C++ algorithm, not Lean formalization. The theorem is a finite positive-tolerance proximity bound, not an inclusion by itself.
