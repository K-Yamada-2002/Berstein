# Basic finite-component dichotomy for classical approximation constants

Independently reviewed from PR #152, fixed head 1c682d82749c0498c274cea23d71f9a8bb4a432a, 28 December 2026 JST. Original components directory and fixed main base b922bc5e1be9303d075ba8d838f1e4eaf8cde0d9. The verified finite-cut and pressure inputs from main (see below) are byte-identical at both commits. No priority claim, no new numerical interval or spectral gap.

Let X_t be the classical Markov sublevel shift, d(t) the Hausdorff dimension of its one-sided continued-fraction projection (arm dimension), G(t) the set of irrationals in (0,1) whose Lagrange constant is t. Define S to be the set of heights t at which d(t−ε)<d(t+ε) for all sufficiently small positive ε.

**Theorem.** On I=(4.082,4.52173), exactly one of:

* t∈S; then t∈L∩M and dim_H G(t)=dim_P G(t)=d(t)>11/20.
* d is constant on a neighborhood of t; then dim_P G(t)≤4/25 (including empty levels).

Moreover, on I, dim_P(L minus S)≤8/25 and dim_P(M minus S)≤22/25. The statements concern packing dimension of the indicated differences, not upper box dimension of their closures. In the two restricted ranges (4.082,4.116), (4.217,4.32) all L points outside S are isolated, S=L′ relative to those ranges, and dim_P(M minus S)≤sup d on the range in question.

The support criterion is equivalent to approximation by periodic maxima with arbitrarily long runs of 2, simultaneously with arbitrarily small error. Consequently the conjecture [4.1,4.52]⊂L is equivalent to strict increase of d on that interval, or dim_H G(t)>4/25 at every point, or the periodic approximation property at every point. These are reductions, not a proof of the conjecture.

**Proof and trust boundary:** [proof.md](proof.md) reconstructs the component argument, makes the pressure/loop/mass arguments independent of the unreviewed endpoint and approximation-rate work, and uses the existing continuity theorem on (4,4.4) to justify S=L′ in the two restricted ranges. The finer .08/.06 claims, additional endpoint examples and conjugate/rate conclusions are **not** included.

## Reproduction

From the repository root, Python 3.10+ standard library, assertions enabled:

    set -eo pipefail
    p=theory/verified
    d="$p/2026-12-28-component-dichotomy"
    python3 -BS "$p/check-binary-pressure.py" | diff -u "$p/binary-pressure.json" -
    python3 -BS "$p/2026-12-27-pressure-support/check_independent.py" | diff -u "$p/2026-12-27-pressure-support/independent.json" -
    python3 -BS "$d/four.py" | diff -u "$d/four.json" -
    python3 -BS "$d/audit_pr152_four.py" | diff -u "$d/pr152-four-independent.json" -

The finite data are exact: all six necessary quaternary bans, 149 forced-prefix comparisons, nonadjacent cut order and safety checks, five fan weight sums, and an absolute pressure upper bound. The new checker uses independent integer matrix folding and different 160-bin/90-step pressure parameters, compared with the original checker. It uses scale 2^49, literal closed-bin intersection and upward integer rational-power rounding. All four comparisons passed; they establish the finite inequalities, not a machine formalization of the infinite analytical argument.

The only prior analytical dependencies are [verified ternary cut proof](../2026-12-27-pressure-support/proof.md#cut-definitions-and-independent-finite-guards), [restricted ternary cut proof](../2026-12-27-pressure-support/proof.md#better-cuts-in-restricted-ranges), [verified binary pressure proof](../grid-pressure.md#1-elementary-pressure-and-exact-binary-threshold) and [verified continuity of d on (4,4.4)](../grid-pressure.md). See SOURCE-SHA256SUMS for their pinned exact files. Classical Perron limit formula, Legendre criterion, Hausdorff/packing dimension standard countable stability and mass distribution are standard elementary facts used explicitly in the proof. No unverified PR sections enter.
