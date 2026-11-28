# Recovering the guarded interval immediately below 4.3775

The three grafts in this certificate give
**[4.37719584, 4.3775] in both the ternary Lagrange and Markov spectra**.
They attach to the previously verified component at the exact endpoint 4.3775.
This does not establish that 4.37719584 is the true left endpoint.

The arithmetic coverage graph, its forbidden words `1313,3131,21312`,
the 676 ordered geometries, and all 4,644,327 adopted bits are identical
to the [previous independent certificate](../2026-11-27-mixed-floor/README.md).
What changes is the **all-position guard**. Rather than lower the common
threshold at all three short roots, use the actual, longer outward prefix
pairs `111132/13321`, `111132/133213`, and `111133/133211`. The shorter
symmetric root still has competing heights near 4.377495. The narrower
prefix pairs exclude those competing configurations without adding any
forbidden words or constraining the infinite continuation further after
the selected prefixes.

For each pair the independent rational guard bounds every nonmarked
height by 4.37719584. Two guard checks are included: the radius-14
branch-and-bound proof already used in the earlier certificate, and
a separate calculation which uses the alternating-order extrema
of legal tails at positions near the mark. The latter checks all positions
at distances up to 14 in the fixed-word setting and uses an exact
background bound for positions farther away. It does not rely on tail
endpoints computed by the graph generator. The three physical band runs
are independently checked for concrete legality, scale ratio, shape,
adopted bits, dyadic inward endpoints, and exact overlaps.

Each marked height in the stated interval is therefore the maximum of
its ternary two-sided sequence. The unchanged suffix-sensitive padding
from the earlier proof gives a one-sided sequence at every covered
height: append the prescribed pad after each legal arm cut, use at
least five 2s between reflected pads, and concatenate centered blocks
with lengths tending to infinity. Marked heights converge to the
same value, and the new noncentral bound controls other heights.
This proves inclusion in both spectra, not a Lean formalization.

## Reproduce

```sh
bash research/2026-11-28-mixed-guard-grafts/verify.sh
```

The default replay independently checks the new work, regenerates both
pinned inputs, and checks the hash and completeness of the earlier full
closure report. It does not claim a second full 676-geometry audit.
Use `--full` to rerun the inherited graph audit as well.
