# Height sublevels and symbolic dynamics

[Theory index](../README.md)

For a bilateral word $a$ let $H(a)=\sup_i\lambda_i(a)$. Write $X_t$ for
the shift of words with $H(a)\le t$, specifying the alphabet when needed.

## Multiplicity of equal heights (analytical)

Three equal Perron heights at distinct positions force the entire
bilateral word to be periodic. Two equal rational heights force both
outward arms to be eventually periodic; when the common rational height
is the global maximum, both tail limsups are strictly smaller.

[Self-contained continued-fraction matrix proof](../../research/2026-12-25-height-multiplicity/README.md).
This is a statement about a given witness, not a classification of all
representations of a value.

## Finite-state obstruction (computer-assisted)

For every reduced rational in $[4.1,4.52]$ of denominator at most 220
(6,184 total), the full ternary height sublevel shift is nonsofic.
The splicing proof also rules out a finite graph presentation of the full
classical sublevel. Quantitative lower bounds for finite approximations
at selected levels apply to sandwiches $X_t\subseteq Y\subseteq X_{t+\epsilon}$.
For example at $340/79$ and $\epsilon=10^{-80}$, any finite forbidden-word
presentation of such a sandwich needs a ban of length at least 341.
This is not a lower bound on the complexity of a safe proper subset
used in an interval construction.

[Proof, exact enumeration and certificates](../../research/2026-12-25-rational-sublevel/README.md).

## Universal finite-memory upper bound (analytical + exact arithmetic)

For ternary digits, use centered length-$2r+1$ forbidden windows whose
free-tail lower height bound exceeds $t$. The resulting SFT $Y$
satisfies $X_t\subseteq Y\subseteq X_{t+E_r}$ for the explicit
Fibonacci-based error $E_r$ in the proof. For example, length 385 suffices
uniformly for error $10^{-80}$, versus the preceding lower bound of
341 at one rational level.

[Proof and rational audit](../../research/2026-12-25-memory-upper/README.md).

## Return ceilings (computer-assisted)

Every finite block of an actual classical witness $H\le4.3$ embeds in
a periodic word of height at most $4.300000000000833305$ by adding at
most 69 digits; a one-sided infinite prefix can be padded by at most
11 digits and then all 2s under the same ceiling. An independently
verified finite outer SFT supplies the bounds. This is not a periodic
approximation *at exact threshold 4.3*.

[4.3 proof, two exact graph implementations and ban audit](../../research/2026-12-25-return-430/README.md).


## All-path right-gap semidecision (2026-12-26)

For a rational $4<t<4.4$, an exact algorithm halts iff $(t,t+\delta)$
is disjoint from the classical Markov spectrum for some positive $\delta$.
It prunes only states without bi-infinite paths, retaining transitions
between different recurrent components. The global graph maximum is
itself a Markov value, so a true right-hand gap forces a uniformly
bounded new strike length at each nonhalting iteration. At a halt the
forbidden-word shift is exactly the sublevel $X_t$. This is a
semidecision, not a membership or interval decision algorithm.
[Analytical proof, executable and separate rational cap verification](2026-12-26-all-path-gap-sieve/README.md).
The samples test already-known gaps; the executable conservatively
reports unresolved arithmetic at equality, and no new gap is claimed.

A separately reviewed [finite-rank C++ discovery implementation](../../research/2026-12-26-rank-gap-sieve/README.md)
uses suffix failure links and alternating prefix rank keys, with GMP
arithmetic and atomically saved strike sets. Its two known-gap samples
are independently certified. The discovery program's resource and
depth limits do not decide membership or establish a new gap.

## Genuine Markov gap endpoints (independently reviewed, 2026-12-26)

For a bounded complementary component $(a,b)$ of the classical Markov
spectrum, $X_a$ is an SFT and there are finitely many centered height-$a$
witnesses, each with eventually periodic arms. At the right endpoint
the near-height fiber with global height capped at $b+r$ has covering
number $r^{-o(1)}$ at radius $r$. In particular its exact centered fiber
has upper box dimension zero. Invariant measures on $X_b$ supported off
$X_a$ have entropy zero; the geometric pressures and equilibrium sets
agree around their positive common dimension.

[Analytical proof, including the uniform prediction and two-arm counting
arguments](gap-endpoint-fibers.md). A right-end witness with finitely many
high marked windows is eventually periodic on both arms. In particular
if $b
otin L$ then every witness at $b$ has this form. Such an endpoint
has algebraic degree at most four; if a witness attains its maximum twice,
at most two. [Independent finite-marker proof](right-end-finite-markers.md).
These are restrictions on endpoints of *genuine* gaps, not an exclusion
near an unproved candidate or a classification of accumulating gaps.

## All-component Lagrange right-gap semidecision and graph compression

For rational $4<t<4.4$ the analogous exact Lagrange procedure takes the
maximum **only over every edge internal to a cyclic SCC**, not over
inter-component paths and not just the all-2 component. That recurrent
maximum is attained as a Lagrange limsup by joining longer centered
segments within the component. A one-sided path eventually stays in
one component. Thus the same strict strike argument proves a right-gap
semidecision for classical $L$. The corresponding continuous-height
argument on a finite full shift is an exact-oracle criterion, not an
unconditional computability assertion.

[Proof, independently checked deterministic quotient and compact replay](2026-12-26-recurrent-gap-sieve/README.md).
The quotient preserves all labeled bilateral paths; the recurrent and
all-path caps can differ, as the independently checked fixture shows.
Fresh searches did not find a global gap.
[Three exact periodic common-spectrum points](../../research/2026-12-26-periodic-points/README.md)
include a point within $2.3\cdot 10^{-10}$ of the lower endpoint of an
earlier fixed-entrance local hole, with all cyclic heights checked by two
independent arithmetic routes.

## Principal component and dimension dichotomy (2026-12-28)

On (4.082,4.52173), support S of increasing arm dimension has full
generator dimension d(t)>11/20 at each point of S; the complement
has generator packing dimension at most 4/25. Outside S, packing
dimensions of L and M there are at most 8/25 and 22/25 respectively.
In the two stated restricted ranges nonprincipal components are simple
cycles and S=L'. Berstein's conjecture is equivalent to strict increase
of d on [4.1,4.52].
[Self-contained basic proof and exact checks](2026-12-28-component-dichotomy/README.md).

### Past-conditioned refinement and flat-interval bounds

Independent dyadic and original exact branch/pressure replays reduce
the small generator alternative on [4.1,4.52] to packing dimension
at most .06. Thus the conjecture is equivalent to generator Hausdorff
dimension >.06 at every point there. S is the relative closure of
all-2 padded finite maxima. Promoting the absolute and relative
finite mesh results to S gives dist(z,S)≤1/(2·10^13+1) on the whole
target and dist(z,S)≤|z−(2+√5)|/(2·10^11+1) on [4.217,4.52].
Every flat interval fully inside the target has width <10^-13.
No claim of strict increase follows from positive error.
[Refined proof and independent replays](2026-12-28-component-refinement/README.md).

## Rational full-sublevel description complexity (analytical)

For rational $q$, let $\delta=\dim_H D_q$ for the actual marked
fiber. The minimum forbidden-word count $b(\epsilon)$ and minimum
digit-graph vertex count $v(\epsilon)$ for a full sublevel sandwich
between $X_{q-\epsilon}$ and $X_{q+\epsilon}$ satisfy
$1+b(\epsilon)=\epsilon^{-\delta+o(1)}$ and
$1+v(\epsilon)=\epsilon^{-\delta+o(1)}$; when $\delta>0$ the shortest
possible longest prohibition grows on the order of $\log(1/\epsilon)$.
The proof also treats one-sided sandwiches and does not assert that
selected interval-witness certificates require this many words.

[Proof](../../research/2026-12-28-rational-dimension/graphs.md) and
[independent analytical review](../../research/2026-12-28-rational-dimension/audit.md).

## Periodic-only marker near 4.12737

Every word containing 21323 or its reversal and with classical Markov
height at most 4.1273712733 is, up to shift and reversal, the orbit
of period 21323313, of height $5\sqrt{10309}/123$.
This marker-specific statement is not a gap in the full spectrum.
[Proof and exact finite checker](2026-12-28-mark-21323/README.md).

## Exact cost of a maximal run of digit 4

The minimal global height for a finite maximal odd run of $n$ 4s is
$\sqrt{(9/2)^2+4/d_n^2}$, where $d_0=1,d_1=4,d_{n+2}=4d_{n+1}+d_n$.
All even run minima are strictly increasing to 4.5, with four exact
eventually periodic exterior recipes. Odd minima decrease to 4.5;
a half-infinite 4-run with a transition has minimum exactly 4.5.
Finite run minima also coincide with the least Lagrange limsup for
infinitely many such runs. These are specified-word thresholds,
not classical gaps.

[Proof and separate exact reciprocal-window replay](../../research/2026-12-28-four-runs/README.md).

## Finite isolated orbits at non-Lagrange right endpoints

For a genuine Markov gap `(a,b)`, `4<a<b`, with `b∉L`, impose
that a double maximum of any witness of `b` has even separation.
This is automatic for degree-four algebraic `b`. Then
`X_b\X_a` is a finite union of shift orbits, each point isolated in
`X_b`, and `X_b` is sofic. For the oriented join graph of these
orbits, let `k` be the maximum path length in vertices (including an
isolated vertex). The sharp farthest surviving finite-form gap error
in any fixed `[c,b]`, `a<c<b`, is of order `Q^{-2/k}`. In degree
four, `k=1`. The result assumes an actual gap and a non-Lagrange
right endpoint; no example having these conditions or `k>1` is
established here. [Independent proof reconstruction and exact sign
audit](2026-12-29-endpoint-bridges/AUDIT.md).

## Quadratic two-peak classification and irrational gap caps (2026-12-30)

[Exact bounded-coefficient classification and finite-orbit argument](../../research/2026-12-30-conjugate-reviewed/README.md):
349 words with two equal maxima in [4.1,4.32], nonzero quadratic trace,
primitive leading coefficient at most 512 and eventually periodic arms,
give 347 distinct heights, all two-sided accumulation points in both
restricted spectra. A genuine irrational right gap cap outside L has
only finitely many additional shift orbits and its sublevel is sofic.
The actual-gap hypothesis is essential; no gap or interval is asserted.
