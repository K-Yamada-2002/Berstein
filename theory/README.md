# Theory of the Lagrange and Markov spectra

This directory is the subject-based entry point for theoretical results
developed during the Berstein project. It is separate from the chronological
experiments in research/ and from the [interval registry](../data/intervals.json).

The aim is to make the mathematical content easy to find without moving
working proof sources, scripts, or certificate files. The linked research
notes remain the canonical proofs and replay instructions. Statements below
are not assertions of literature priority.

## Results on main

| Theme | Contents |
| --- | --- |
| [Rational heights and equality fibers](verified/rational-fibers.md) | Rational CF sums, finite-state algorithms, quadratic witnesses, strict generators, dimensions and proximity of exact spectral witness fibers. |
| [Height sublevels and symbolic dynamics](verified/height-sublevels.md) | Multiplicity of Perron heights, nonsofic sublevels, finite-memory sandwiches, periodic approximations, return bounds, all-path gap semidecision, endpoint fibers and finite-marker periodicity. |
| [Local structure and interval criteria](verified/local-structure.md) | Quantitative neighborhoods, conditional stable-band transfer, finite-defect return criteria, projective interpolation, exact endpoints, uniform dimension-increment bounds, absolute continuity and derivative criteria, and derived-set obstructions. |
| [Global scattered Markov values and perfect kernel](verified/2026-12-29-global-scattered/README.md) | Real biquadratic restrictions, finite Cantor–Bendixson rank, and through-cycle-tail obstruction for hypothetical scattered accumulation values. Does not prove M′=M″. |
| [Local dimension and one-ended approximation](verified/2026-12-30-local-dimension/README.md) | Finite component formulas, exact Lagrange levels, local dimensions, and a conditional reduction of Berstein's conjecture. |
| [First occurrence of 3132 and 23-digit palindrome chains](../research/2026-12-30-3132/README.md) | Exact restricted minima, uniqueness, periodic forcing and word-removal reductions for the low part of Berstein’s interval. These are not gaps in the unrestricted spectra. |
| [Two-word projective fibers](verified/2026-12-30-projective-mirrors/README.md) | Explicit positive-dimensional equality fibers at realizable pasts, a nonsquare determinant obstruction to finite marked prefixes, and an unconditional extremely small upper bound on interval radius. No low interval is proved. |
| [Rational-hole covers: forced extensions at denominator peaks](verified/2026-12-30-rational-hole-peaks/README.md) | Exact necessary continued-fraction restrictions for an irredundant exclusion cover, including 33/321 and 322 exclusions. No actual new spectral gap. |
| [Simultaneous heights for two lattices](verified/2026-12-30-two-lattices/README.md) | Uniform bound 6√1495/53 in every projective double class; quadratic conjugate pairs in rational classes, and a conditional improvement of the simultaneous upper height. |
| [Two-lattice quadrilaterals and prescribed crossings](verified/2026-12-30-quadrilaterals/README.md) | Generic crossed-side reduction, sharp four-digit cutoff, and exact prescribed-side height obstructions. These do not determine the best freely chosen chord. |

These pages distinguish:

- **Analytical proof:** a self-contained argument, possibly with classical external results.
- **Computer-assisted proof:** an argument with exact finite checks and a proof of the passage to infinite continued fractions.
- **Conditional theorem:** the implication is established, but a stated hypothesis (such as a stable covering band) may still be unproved.

A theorem about representing arms, safe backgrounds, or large sets of
spectral points is not automatically an interval-inclusion theorem. A
conditional result does not settle its hypothesis. None of these labels
implies Lean formalization; see [the Lean guide](../docs/lean-guide.md).

## Work in review

- [Astra Persistent research, 25 December 2026](drafts/2026-12-25-astra-persistent.md):
  the submitted analytical PR stack, its dependencies and review status.
  These are not part of the accepted theorem index until checked.

## Workflow

When a theoretical result is independently reviewed, record the precise
statement, proof link, assumptions, and finite checks (if any) in the
appropriate theme page. New theoretical papers or proofs can live directly
under theory/ when they no longer depend on a dated research layout. Keep
the original reproducibility paths and commit-level citations intact. If
a result is still being developed or is only partially checked, list it
in drafts/ and label the unresolved obligations. Keep the separate
[method change log](../docs/method-changes.md) for algorithmic innovations
and the [research guide](../docs/research-guide.md) for numerical proofs.

日本語の証明・メモも歓迎。理論的な定理と証明、計算機援用の前提、
未検証の証明案を分けて整理する。
