# Exact algebra for ratio-affine moving height bands

This is a proposal for a stronger table representation, with a rigorous local algebraic reduction. No closed table or interval is asserted.

Let r,s be the two past shapes, q the right width proportion, and let a,b denote the two normalized left child endpoints, c,d the right endpoints after reflecting by the parent relative orientation. Write L=b-a, R=d-c, D=(1-q)L+qR, O=(1-q)a+qc and q'=qR/D. All widths are positive for legal nonempty cylinders.

A child target endpoint that moves affinely with its ratio, f(q')=A+Bq', projects to

    O + D f(q') = (1-q)(a + A L) + q(c + (A+B)R).

If the left word flips orientation, replace f by 1-f, so (A,B) becomes (1-A,-B). This is an exact cancellation of the ratio denominator. The endpoint on either side is affine in **the same parent q** even though q' itself is fractional-linear. A parent moving band endpoint may likewise be represented as (1-q)x+qy. Hence every moving-interval chain condition (entry, overlap of consecutive intervals, exit) is affine in q after the child's ratio-bin guard has been checked. It suffices to check those chain inequalities at the two q endpoints; do not compare an interval's worst lower endpoint at one q with another interval's worst upper endpoint at a different q if proving a same-q chain.

For fixed shape boxes r∈I, s∈J, each chain inequality at a q endpoint has the form

    (1-q) P(r) + q Q(s) >= 0,

where P and Q are signed sums of a few normalized cylinder endpoints, with rational coefficients. For a tail endpoint x,

    A_r(x)=(x-a0)/(b0-a0) * (1+r b0)/(1+r x)

has a strictly positive denominator throughout legal r. One can independently bound P and Q below on I,J by clearing positive denominator products and verifying a univariate polynomial inequality, e.g. via exact Bernstein coefficients after affine substitution r=l+(h-l)t, or rational bisection. This separates the two shape axes rather than treating a generic trivariate polynomial. It yields a sufficient local rule whenever (1-q) inf P + q inf Q is nonnegative at both ratio endpoints. The shape extrema can also be conservatively enclosed by independent interval arithmetic. Neither statement depends on the coefficients A,A+B being in [0,1], but those coefficients give convex combinations and simplify bounds if they are.

The global proof requirement is unchanged: **each** retained moving band must be covered for **every** allowed parameter point by a finite collection of legal child moves whose child ratio/shape parameters reach retained bands and whose word lengths diverge on both sides along recursive paths. Subdivide parameters if a move's child ratio crosses a child-bin boundary; alternatively prove compatible donor bands in both bins. An affine endpoint family only addresses erroneous loss caused by rigid horizontal band grids or separate-q extrema. It does not imply a stable interval without a full closed table.

This reduction motivates the quantile-aligned moving-cluster grid pilot. Grids are piecewise-affine in q within each ratio bin, with literal rational endpoints at bin boundaries. Discovery quantiles are not used for proof; one would certify the resulting literal moving cells and every legal move separately. Adjacent bins can use the same moving-grid values at shared boundaries to eliminate artificial donor jumps. The fixed-cell corner obstruction does not apply to these moving bands. A moving-grid necessary fixed point alone is not sufficient for interval inclusion.

At a child ratio cut \(\rho\), for fixed r,s the exact parent cut is

    q = rho L / ((1-rho)R + rho L).

This follows by solving qR/((1-q)L+qR)=rho. For a shape box, enclose L,R by independent positive rational bounds, then the cut itself is bounded monotonically above/below. A subbox can be split at these cut intervals to retain parameter-dependent donor choices instead of requiring the intersection of all child logical masks. When neighboring moving grids agree at the shared q boundary, the same logical endpoint is identical there by construction, but interior differences of the donor masks remain a separate obligation. This is a possible integration point for the already verified conditional subbox/parent composition framework; it has not been promoted to a closure proof.
