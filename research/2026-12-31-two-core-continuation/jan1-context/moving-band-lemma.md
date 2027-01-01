# Coupled moving-band overlap: a sufficient local-cover lemma

## Statement

Let P be a fixed set of allowable **common physical parameters** for a
source row: e.g. two source shapes, ratio, source chart extrema, and any
required finite history/monitor conditions. For every p in P let each of
finitely many chosen donor moves j be legal, with the required weight or
rank conditions and its certified donor band. Its inwardly mapped closed
source-height interval is B_j(p) = [l_j(p),u_j(p)]. Here "inwardly mapped"
means a genuine sufficient band at the actual p, not the intersection
over all p.

Suppose a finite connected graph on these donors has the property that
for every edge (j,k) and **every common parameter p**,

    u_j(p) - l_k(p) >= 0,  u_k(p) - l_j(p) >= 0.

Suppose vertices j_- and j_+ (possibly the same) satisfy, for all p,

    l_{j_-}(p) <= a,   u_{j_+}(p) >= b.

Then the fixed closed interval [a,b] is contained in the union of the
donor bands at every allowable p.

Proof: at each fixed p all edge-linked closed bands intersect. A finite
connected chain of intersecting intervals has connected union, hence a
closed interval containing its extreme endpoints. The two exterior
inequalities imply it contains [a,b]. No fixed pointwise ordering of
bands, continuity, or common intersection of all donors is required.
Only a spanning path/tree is necessary. Strict inequalities are
convenient arithmetic margins; endpoint equality is mathematically
sufficient.

This can be stronger than first intersecting every moving band over P and
then taking their union. Bands can shift together and overlap uniformly
even when their fixed inward intersections are disjoint or empty.

## Faithful donor and ratio assumptions

A chosen donor is allowed only on the SAME source parameter box and
actual monitor context as the others. The two arms' past shapes and
source ratio must denote the same actual physical parameters in each
overlap inequality. Do not combine rows of unrelated charts or
incompatible histories.

For each donor, enumerate every possible outward ratio bin and both
orientations if relevant. The current prototype intersects the allowed
rank-band intervals in the donor's normalized q-coordinate (reflected
where necessary) over *all possible bins*. A common q-band is sufficient
for every actual p. Consequently every B_j(p) in the graph is a genuinely
admissible donor band. This is conservative: a future verifier may instead
partition P into common exact ratio strata and use different bands in
different strata, provided that for each stratum all chosen donors are
valid and both overlap inequalities hold at the same p. Merely observing
overlap of independently outward approximations, or mixing possible
ratio rows from incompatible p, is not sound.

For H2, legal words are checked against the actual activated-prefix
monitor; previous rank bounds are enforced, including all live residual
suffixes (see activation correction). The removed and new finite pasts
satisfy the strictly increasing integer weight condition. B7 can reuse
this sufficient-cover lemma with its own legal transition/rank conditions;
it does not borrow H2's language, chart, or proof receipts.

## Exact overlap inequalities

For source chart extrema m < M, source reverse shape r, and a virtual
tail x (possibly from a rewound finite past), use

    F_r(x) = (x-m)/(M-m) * (1+r M)/(1+r x).

If two virtual tails are projectively represented as x=A/B, y=C/D,
the common-source difference is

    F_r(x)-F_r(y)
      = (AD-CB)(1+r m)(1+r M)
        / ((M-m)(B+r A)(D+r C)).

This expression cancels the large common displacement exactly. The
denominator signs must be fixed over the whole relevant parameter
rectangle; crossing zero is refused. For each endpoint's new CF tail
coordinate, A,B,C,D are linear forms from the appropriate exact integer
prefix/rewind matrices. With other variables fixed, each separately is
fractional-linear and monotone in its own tail coordinate, so endpoint
corners suffice. The common factor (1+r m)(1+r M)/(M-m) is positive,
increasing in m and decreasing in M (check both extrema and bracket
sign). For a bounded r-interval, the numerator quadratic and absolute
denominator quadratic have positive Bernstein coefficients when the
denominator affine factors have a fixed sign. The minimum/maximum of
their coefficient ratios bound their ratio exactly. The independent
checker computes the same Bernstein coefficients by polynomial
evaluation at the two endpoints and midpoint rather than by multiplying
affine endpoint coefficients.

A normalized donor band boundary with fraction q is the linear
interpolation (1-q)F(x_0)+qF(x_1) of its two mapped tail-hull endpoints.
To compare two such boundaries, write the difference as the sum of the
four pairwise shared-source differences with nonnegative products of
the two interpolation weights. Enclose that sum in exact arithmetic.
Apply the orientation reflection on the right arm consistently, and
combine the two arm differences with the common positive source ratio
rho: (Delta_L + rho Delta_R)/(1+rho). For the two directed overlap
inequalities calculate a rigorous lower bound >= 0. Enclosing each
pairwise difference separately is still conservative; it avoids the
much larger independent displacement uncertainty of unrelated endpoint
intervals.

## Finite control and exact independent replay

On the actual exceptional-history residual sample (leaf16 of the
preimage-clipped partition), take the source shape, ratio and height
neighborhood of radius 10^-7 around its exact physical point. The
balanced depth26 pilot found 215 geometrically admitted moving bands
with common valid normalized donor bands. The uniformly inward-only
residual total width was 7.77071192990686e-8. The uniform-overlap
components reduced it to 6.72203512285302e-8. These decimal values merely
display exact rational sums.

The saved minimal chain is independently replayed from raw pinned
rank files and the activated monitor: every possible ratio row, old
rank band, actual live suffix, increasing weight, exterior endpoint
and both directed overlaps are checked. The exact extra width is
approximately 1.04867680705384e-8, in two pieces; unresolved remainder
remains, so no whole local cover or interval is claimed.

The earlier separate radius-10^-7 control at the pre-preimage physical
sample yields additional width approximately 3.53852911061956e-10:
9 donor bands and 6 directed-pair overlap checks in minimal connecting
chains, independently replayed. The radius-10^-8 control yielded no
gain; a radius-10^-6 attempt timed out. These are local controls, not
a general convergence theorem.

Reproduction: moving-band-preimage-point.py generates the component
proof; extract-moving-chain.py reduces each spanning tree to the
connecting path between the extreme endpoint witnesses. The independent
audit-moving-preimage.py replays the minimal paths. The ordinary moving
control uses moving-band-components.py and audit-moving-chain.py.
For transfer to B7, choose actual common source parameter boxes and
retained rank-valid donor choices from its verifier. Preserve the exact
ratio-stratum and history conditions before allowing any new local
band. If only some overlaps pass, credit only the connected subchains
whose exterior bounds are proven, not the entire candidate union.
