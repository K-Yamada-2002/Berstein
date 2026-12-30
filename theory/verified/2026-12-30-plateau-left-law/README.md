# Left endpoints of dimension plateaus: power law with log-periodic phases

Independent analytical reconstruction of [owner PR #152, pinned e30d9595cdf381f5eb113e019e55f92514dd0a4f](https://github.com/K-Yamada-2002/Berstein/tree/e30d9595cdf381f5eb113e019e55f92514dd0a4f/research/2026-12-29-endpoint-laws), December 30, 2026. This concerns the one-arm dimension d(t), not the Hausdorff dimension of a set of heights.

Suppose t>4 is nonintegral, t belongs to the support of the Stieltjes measure of d, and d is constant on some [t,t+g], g>0. Write s=d(t). Then t is a real algebraic number of degree 1, 2 or 4, and for some xi>0,

    d(t)-d(t-r) = r^(2s) (F(log(1/r)) + O(r^xi)).

Here F is a continuous function on a finite phase torus evaluated along its diagonal flow, bounded above and away from zero. The [proof](proof.md) gives an explicit formula with positive Hausdorff measures in two fractional-linear coordinates at the extremal arm tails, including the angular restrictions for coincident maxima. A quadratic t gives a periodic F (possibly constant); degree four yields a genuinely nonconstant F with no nonzero period and the liminf/limsup dilation inequalities stated below. The [density proof](density.md) gives the local derivative analogue with a rate in L^p for some p>1. None of these statements rules out such an endpoint, proves an actual spectral gap, or extends a certified spectral interval.

## Exact dependency boundary

The independent main [periodic-normalization proof](../2026-12-29-periodic-normalization/README.md) gives uniform word masses and Hölder d, exponential periodic normalization and marginal convergence (P5–P8), uniqueness and mixing of equilibrium, equal equilibrium laws on a plateau, and positive Hölder B(t). The independent [fixed-ceiling proof](../2026-12-29-ceiling-tangent/fixed-ceiling.md) gives p_b >= c[d(b)-d(a)] from its plateau criterion, the slope concentration estimate with an additional smooth map (Section 1.2), slope averaging (S1), and the global L^p density/translation modulus. The present proof invokes these analytical results, not the finite checks cited by the owner. For the finite-type component we give the full-support equilibrium explicitly; standard finite-state graph and dimension arguments are detailed in the proof. The algebraic trace and tie arguments are reconstructed here rather than inferred from the unreviewed owner conjugates package.

Only the **general left law** and its degree/phase consequences are asserted in this package. No finite endpoint enumeration, new numerical value, or general right-end theorem is claimed. The proposed right-law examples require separate finite classification, guard and path-membership checks before their application. No Lean verification or literature priority claim is made. This proof has no new substantial numerical calculation.
