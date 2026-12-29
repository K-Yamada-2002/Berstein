# Astra Persistent research — 25 December 2026

[Theory index](../README.md)

The following eight draft PRs were submitted as a dependency stack.
This page is a review roadmap, **not** a list of established theorems.
The statements are claims of the respective drafts, with their scope
and outstanding proof obligations. Proof sources are linked at fixed
commits so that review does not depend on later edits to a branch.

## Numerical companion (independently verified)

[PR #127](https://github.com/K-Yamada-2002/Berstein/pull/127) reports
$[4.31180159050316831821970,4.52005]\subset L_3\cap M_3$ via four
simultaneously avoided active words and localized rerouting.
[Source and proof](https://github.com/K-Yamada-2002/Berstein/blob/971a7eadc8f2f807ddc4b129a3702bfc1c98f720/research/2026-12-25-revisable/local/README.md#8-四語を併せた追加検算).
Independent full replay completed on 25 December JST: all 19 rank layers,
the exact early and final rank hashes, all 106,158 flag bindings, all
964,620,563 inverse boxes and every later closure phase matched. The
original noncentral checks and upper attachment also matched. The
numerical result is now accepted in the interval registry.
[Independent execution record](../../research/2026-12-25-revisable/independent-2026-12-25/README.md).
This does not independently accept the separately proposed analytical
proofs below.

## Analytical research in review

| PR | Claimed subject, not an accepted theorem | Pinned proof |
| --- | --- | --- |
| [#128](https://github.com/K-Yamada-2002/Berstein/pull/128) | Higher-order bound on **total** missed length near 4.1 (and 6,184 rational points); density one, not interiority. Classification restricted to at most two Farey-cell pairs per stage. | [Density](https://github.com/K-Yamada-2002/Berstein/blob/8f4865ca1daf1aeb0302693bf89db178802412c1/research/2026-12-25-revisable/density/README.md), [smoothing](https://github.com/K-Yamada-2002/Berstein/blob/8f4865ca1daf1aeb0302693bf89db178802412c1/research/2026-12-25-revisable/density/smoothing.md), [two-pair classification](https://github.com/K-Yamada-2002/Berstein/blob/8f4865ca1daf1aeb0302693bf89db178802412c1/research/2026-12-25-revisable/farey-cells/three.md) |
| [#129](https://github.com/K-Yamada-2002/Berstein/pull/129) | Obstructions to particular scale synchronization and sufficient conditions for returning with revisable pasts. | [Scales](https://github.com/K-Yamada-2002/Berstein/blob/38c77d7c4b53edadf7f2d4be3238e7e284e1043b/research/2026-12-25-revisable/scales/README.md), [bilinear return](https://github.com/K-Yamada-2002/Berstein/blob/38c77d7c4b53edadf7f2d4be3238e7e284e1043b/research/2026-12-25-revisable/bilinear/README.md) |
| [#130](https://github.com/K-Yamada-2002/Berstein/pull/130) | Sharp arm-dimension increment at 4.1, proposed $d'(4.1)=0$, and short-window pressure estimate (with a window-width hypothesis). | [Pressure](https://github.com/K-Yamada-2002/Berstein/blob/4e362ea80c10b2c850c2ea92b5def54c3f4ff8ac/research/2026-12-25-revisable/pressure/README.md), [windows](https://github.com/K-Yamada-2002/Berstein/blob/4e362ea80c10b2c850c2ea92b5def54c3f4ff8ac/research/2026-12-25-revisable/windows/README.md) |
| [#131](https://github.com/K-Yamada-2002/Berstein/pull/131) | Relating interval inclusion to dimension growth, finite-stage gap detection and claimed zero upper box dimension at certain gap right-end fibers. | [Interpolation](https://github.com/K-Yamada-2002/Berstein/blob/d20e84e6142337f763224248a650604c01435490/research/2026-12-25-revisable/interpolate/README.md), [sieve](https://github.com/K-Yamada-2002/Berstein/blob/d20e84e6142337f763224248a650604c01435490/research/2026-12-25-revisable/sieve/README.md), [grid estimate](https://github.com/K-Yamada-2002/Berstein/blob/d20e84e6142337f763224248a650604c01435490/research/2026-12-25-revisable/sieve/grid.md) |
| [#132](https://github.com/K-Yamada-2002/Berstein/pull/132) | Proposed local absolute continuity of arm dimension on $(4,4.4)$ using weighted periodic sums. | [Periodic-sum argument](https://github.com/K-Yamada-2002/Berstein/blob/c171e27885395a2f070b958e0f447074af4b316b/research/2026-12-25-revisable/periodic/README.md) |
| [#133](https://github.com/K-Yamada-2002/Berstein/pull/133) | Proposed equivalence of the arm-dimension Stieltjes measure and Lebesgue measure restricted to the spectrum on $(4.082,4.4)$, and power lower bounds. Does not exclude holes. | [Positive derivative](https://github.com/K-Yamada-2002/Berstein/blob/e0c2633d757ca630529bfbbdbd02fd6ddf4aea9f/research/2026-12-25-revisable/positive/README.md), [powers](https://github.com/K-Yamada-2002/Berstein/blob/e0c2633d757ca630529bfbbdbd02fd6ddf4aea9f/research/2026-12-25-revisable/positive/powers.md) |
| [#134](https://github.com/K-Yamada-2002/Berstein/pull/134) | **Explicitly unverified** work-in-progress on the rescaled derivative's limiting distribution at 4.1. | [Profile](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/profile/README.md) |

## Independent review ledger

As of 25 December, the short density and Farey finite checks in #128 and
the noise/synchronization finite checks in #129 have been independently
replayed. The mathematical proofs have additional obligations (renewal
uniformity, geometric and symbolic assumptions, and the full scope of
the classification), so these finite outputs do not alone accept either PR.

The #130–133 analytical arguments received an independent technical reading.
No concrete contradiction has been identified in the main mechanisms,
but the full uniform normalization, frequency, truncation, and limiting
estimates have not all been independently established. The exact finite
binary-tree pressure and coarse lower dimension inputs to the #131 grid
estimate were independently checked. Combining that estimate with the new
[4.1 exact outer fiber bound](../verified/rational-fibers.md) gives a
promising narrower route to $d'(4.1)=0$ with exponent $1.005$, conditional
on acceptance of the uniform grid estimate. This route does not require
the entire sharp asymptotic or the local absolute-continuity theorem.
See the [structural-closure review draft](https://github.com/K-Yamada-2002/Berstein/pull/111)
for detailed review notes and reproductions.

No claim in this list is promoted to the accepted theorem index merely
because the source PR is public or a finite diagnostic passed. Once
independently reviewed, it can be moved to the relevant subject page,
with the analytic proof and computational dependencies explicitly linked.


### Narrow verified portions, 26 December

Three portions have been independently separated from the larger claims:
[finite projective interpolation and suffix-rewrite sufficiency](../verified/2026-12-26-projective-returns/README.md)
from #129, with an additional independent rational Farey sweep of #128's
limited exclusions; and an [all-path Markov right-gap semidecision](../verified/2026-12-26-all-path-gap-sieve/README.md)
proven independently of #131's component and pressure assumptions. The
full PRs remain in review, especially the dependent uniform estimates
and the unverified profile. No new interval or gap is established by
these checks.

### Further reviewed portions, 26 December (evening)

The endpoint and grid-pressure portions of #131 now have separate
independent proofs on main: [gap endpoint fibers and entropy](../verified/gap-endpoint-fibers.md),
[finite-marker right endpoints](../verified/right-end-finite-markers.md),
and [uniform grid-pressure bound](../verified/grid-pressure.md).
The exact two-language pressure threshold and the strict 415-ban lower
pressure bound at 4.1 were independently recomputed with different
meshes and integer arithmetic. The latter yields the narrow unconditional
conclusion $d'(4.1)=0$ (exponent 1.005); all genuine right Markov-gap
endpoints in $(4,4.4)$ likewise have zero derivative. The resulting
theorems do not verify the sharp #130 asymptotic or the dependent
periodic-sum, positivity, and profile claims in #132--134. No new
interval or gap is claimed.

A [readable-marker insertion proof](../verified/marker-pressure-lower.md)
also independently establishes a weaker, two-sided power lower bound
at 4.1 using an explicit four-pair binary return code. It removes the
special-cut pressure comparison from the lower-bound argument, but
the full-dimensional supplied markers and sharp near-height fiber
regularity needed for the exact #130 exponent remain open in this audit.

The sharp two-sided exponent of #130 at $q=4.1$ has subsequently been
[established by a different proof](../verified/sharp-pressure-410.md):
the full exact marked fiber and its Ahlfors regularity, uniform guard
for all mixed seams, near-height proximity, and finite binary exits
give the full-dimensional readable marker supply. Exact independent
graph and pressure checks accompany this reconstruction. The more
demanding short-window condition and the dependent #132--134
statements are still separate review obligations.

The #130 short-window statement has also been independently reconstructed
using a synchronous three-digit-lookahead Markov map, Naud's spectral
estimate, parity-filtered short-log-window counts, and readable
arbitrary-exterior-safe markers rather than the draft's special cuts.
[Proof and independently checked synchronous graph](../verified/short-window-410.md).
This accepts the stated existence of a positive width exponent and the
two-sided pressure/cover estimates, not the original implementation of
every cutting lemma, the exact value of the width exponent, or the
subsequent #132--134 statements.

On 27 December the [density-one part of #128](../verified/2026-12-27-density-one/README.md)
was independently reconstructed using a uniform mixed-norm renewal
estimate, binary smoothing and exact all-6,184 guard checks. It applies
to total missing length with a power error, without implying interiority.

The [power-growth part of #133](../verified/2026-12-27-pressure-support/proof.md)
has an independent proof using separated readable marker positions and
the verified uniform word-pressure theorem, avoiding the periodic trace
estimates of #132. This also gives a pressure-support identity in the
stated sense and Hausdorff-dimension bounds on off-support Markov heights.
It does not accept the full Stieltjes absolute-continuity, derivative
positivity or profile claims of #132--134.

### Subsequent independent reconstructions, 29 December

The main themes of #132–134 now have separately scoped proofs:
[uniform periodic normalization](../verified/2026-12-29-periodic-normalization/README.md)
and [fixed-ceiling total variation and common tangent](../verified/2026-12-29-ceiling-tangent/README.md)
prove the local absolute continuity of d for t≥4 and the positive
power-rate, common two-sided L^p profile at q=4.1. The
[positive lower-slope and inverse-moment theorem](../verified/2026-12-29-positive-lower-slopes/README.md)
proves positivity and differentiability outside a Hausdorff-small
exceptional subset of M, and the equivalent whole-target-interval
positivity condition for Berstein. These are accepted independent
proofs with their own stated assumptions and range; they do not
retroactively approve every line or stronger claim in the original
draft stack. In particular they prove no new real interval in L or M.

See also the [global scattered-spectrum theorem](../verified/2026-12-29-global-scattered/README.md)
and the [local-structure index](../verified/local-structure.md)
for additional independent structural results from the subsequent
owner research branch. The stable intersection hypothesis H
remains unresolved despite the verified boundary-fiber and near-diagonal
analyses.
