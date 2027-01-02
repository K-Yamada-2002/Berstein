# Local structure and interval criteria

[Theory index](../README.md)

## Quantitative neighborhoods of rational points (computer-assisted)

For each of the 6,184 reduced rationals $q\in[4.1,4.52]$ of denominator
at most 220, the established return construction gives constants
$C,\eta,r_0>0$ such that every sufficiently small window centered
at $q\pm r$ with radius $Cr^{1+\eta}$ contains a bounded-period ternary
periodic maximum and has Hausdorff dimension one in $L_3\cap M_3$.
Constants are uniform over the finite list. This bounds the scale of
individual holes, not their total measure and not the existence of a
neighborhood entirely included in the spectra.

[Return and quantitative neighborhood proof](../../research/2026-12-20-rational-windows/README.md).
Earlier [arbitrarily many independent scales at 4.1](../../research/2026-11-26-unbounded-return-scales/README.md)
give complementary near-point hole-width bounds.

## Stable-band transfer (conditional theorem, exact finite checks)

A nondegenerate stable band in the cp35 background, as precisely
specified in the transfer proof, would imply that all the above 6,184
rationals are interior points of both $L_3$ and $M_3$. The finite
transfer hypotheses have been checked; existence of the required
cp35 stable band remains open. Even fulfilling this hypothesis would
not alone guarantee that the neighborhoods connect into one interval.

[Transfer theorem and unreached hypothesis](../../research/2026-12-21-transfer/README.md).

## Interval inclusion and exact gaps

The accepted numerical interval remains indexed in the
[research guide](../../docs/research-guide.md#recorded-interval) and the
[main interval registry](../../data/intervals.json). Its certificate
constructs infinite continued-fraction arms via a closed table and
controls noncentral heights. Exact maximal right-adjacent gaps and
the connected component's right endpoint are proved in the
[right-of-4.52 proof](../../research/2026-11-23-right-of-452/README.md).
These are distinct from local holes in an arbitrary chosen safe model.

For the algorithmic evolution of the interval method itself, including
width-ratio and finite-cover tests, see the
[method changes log](../../docs/method-changes.md).

## Rank-free four-word height guard (2026-12-25)

For the fixed Hazel chart and four state-aware path exclusions used in
draft #127, the exact maximum of the relaxed noncentral height model is
`(8311159988035657 - 339714260 sqrt(10))/1927537420105401`
≈ 4.3118015905031683182196874739754. The 687-state automaton uses no
rank or monitored-run length constraint and its bound plus the
80-digit splice error is strictly below the proposed lower endpoint.
See [statement, proof, and independently regenerated exact check](../../research/2026-12-25-unranked-four-guard/README.md).
This is a verified conditional height result, **not** a verification of
the #127 realizations, rank table, or interval, and not a spectral gap.

## Short Hazel bans and exact lower background caps (2026-12-25)

Adding only `3211`, or adding `21123,31123`, to the original eleven
Hazel bans gives the same exact rooted background cap
$6313/1118-2\sqrt{10}/13-5\sqrt{213}/86$, about 4.311667686668.
Adding all three gives $(2201+65\sqrt{213})/731$, about 4.308678206233.
The ordinary alphabet still has 34 states; six concrete entry bands
below the proposed #127 endpoint are geometrically admissible above
their guard. [Exact graph and root checks](../../research/2026-12-25-short-hazel-guards/README.md).
All six require independent closed-table proofs, so no new interval
or gap is established.

## Ordinary-word version of the four-path guard (2026-12-25)

The original eleven plus six further literal words describe exactly
the rooted four-path avoidance language of #136; independent finite
product equality reduces the alphabet to 63 ordinary states.
A radius-35 guard with 71 cases gives the strict rational height cap
4.31180159050316831821968748 and supports arbitrary-prefix padding
into all-2 separators. [Equivalence, finite tree certificate and
conditional splice lemma](../../research/2026-12-25-digit-four-guard/README.md).
These statements alone do not prove that an interval can be realized.

Once the independently replayed #127 closure is used, the exact relaxed
maximum is itself a proved lower reach: $[B_*,4.312]\subset L_3\cap M_3$,
where $B_*=(8311159988035657-339714260\sqrt{10})/1927537420105401$.
The [equality-case corollary](../../research/2026-12-25-digit-four-guard/endpoint-corollary.md)
uses increasingly long splices, not a fixed strictly lower background
margin. This is not optimality of the left endpoint.


## Finite defects, returns and local uniformity (analytical, 2026-12-26)

For a continuous height on a finite full shift, a maximizing sequence
with both remote literal tails admitted by a common transitive background
of maximum at most the realized value admits a return construction. No
strict positive margin and no uniformly bounded bridge length is needed.
The separate Baire argument shows that pointwise strict finite-defect
witnesses throughout an interval yield uniform central-word, remote
height and escape-width data on a subinterval of every open subinterval.
Neither statement establishes the pointwise hypothesis or any new interval.
[Statements and proof](finite-defects-and-returns.md).

## Projective interpolation and suffix rewrites (2026-12-26)

The independently reviewed parts of PR #129 give a finite
near-identity projective interpolation theorem via alternating four-point
cross ratios, and a conditional stable-band criterion allowing bounded
suffix erasure and nonmonotone widths. The latter uses a sum-minimum
invariant and nonrepeating paths. A returning region for cp35 remains
unproved; no equivalence to (H) beyond reviewed statements is assumed.
[Precise proofs, audits and independent Farey sweep](2026-12-26-projective-returns/README.md).

## Mixed short-language arms (conditional, 2026-12-26)

Use the original eleven Hazel bans plus `3211` on one arm and
plus `21123,31123` on the other. Both orderings independently have
noncentral cap strictly below 4.311667686668, with a separate check
for the fixed central entry. The mixed tagged chart preserves
the two languages under successors and width-order swaps. Atoms 76--83
in the central row yield exact conditional bands below the current
certified interval; actual closed coverage remains unproved.
[Exact generator, independent literal-DFA proof and audit](../../research/2026-12-26-mixed-short-guards/README.md).

## Uniform sublevel pressure and dimension increments (2026-12-26)

For $4<t<u<4.4$ on compact subintervals, writing $d(t)$ for the arm
dimension and $w=u-t$, the near-height paired fiber $E_{t,u}$ satisfies
$d(u)-d(t)\le Cw^{2d(u)}N_w(E_{t,u})\le C'w^{d(u)}$.
The proof establishes uniform fixed-length and geometric-scale word
pressure sums by a four-branch safe splice. The two-language pressure
threshold and 4.1 lower-pressure input are independently checked with
integer arithmetic. In particular $d'(b)=0$ at every genuine right
Markov-gap endpoint $4<b<4.4$, and $d'(4.1)=0$ unconditionally with
the previously verified outer rational-fiber estimate. This is not an
interiority or a sharp increment-asymptotic result.
[Proof and two exact finite pressure checks](grid-pressure.md).

A complementary [readable-marker pressure lower bound](marker-pressure-lower.md)
uses uniform freely concatenable background words and uniquely decoded
high markers. Four exact synchronized binary return pairs give, for small
$r>0$, both increments at $q=4.1$ at least $c r^{2d(q)-0.14}$.
Thus $d$ is strictly varying in every sufficiently small two-sided scale
at 4.1 despite $d'(4.1)=0$. The exact sharper exponent remains conditional
on full-dimensional readable-marker supply and near-height regularity.

### Sharp two-sided power at 4.1 (independently reconstructed)

Let $q=4.1$ and let $D$ be the marked left-arm equality fiber at $q$.
With $\delta=\dim_H D\approx0.244493844793795$, the exact order is
$$d(q+r)-d(q)\asymp d(q)-d(q-r)\asymp r^{2d(q)-\delta}.$$
The independent exact reconstruction of the full fiber uses 39
necessary bans, 936 live paired states, all 40,804 mixed-seam checks,
and a projected 144-state recurrent core. Its Ahlfors regularity,
near-height proximity and finite binary exits supply full-dimensional
readable markers in the previous insertion principle.
[Alternative proof and exact checks](sharp-pressure-410.md).
This recovers #130's sharp power at 4.1, not its short-window theorem
or interval inclusion.

[Free safe words at every geometric scale](safe-scale-words.md) are
a further consequence of the uniform pressure estimate: on a compact
height subinterval, at scale $h$ one has a freely concatenable family
of order $h^{-d(t)}$ words, safe under arbitrary ternary exteriors.
This does not establish a prescribed marked height band.

### Short-window pressure and paired-fiber counts near 4.1

For $r=\max(|a-4.1|,|b-4.1|)$ and $w=b-a\ge r^{1+\kappa}$, some
$\kappa>0$, the independently reconstructed synchronous graph and
Naud's transfer-operator theorem give uniformly
$$d(b)-d(a)\asymp w r^{2d(4.1)-\delta-1}.$$
The radius-$w$ cover number of actual near-height marked pairs is
bounded above by $Cr^{-\delta}(w/r)^{1-2d(4.1)}$, and periodic
witnesses with a unique maximum in the period realize the matching
lower count. In particular on these scales there is no empty
window in either spectrum. [Proof, external input and exact
synchronous graph check](short-window-410.md).
The positive width exponent is existential, not numerically bounded;
smaller gaps and the 4.1 interior question are still unresolved.

### Shape-dependent refinement of the covering chart

The [shape-product method](../../research/2026-12-26-shape-product/README.md)
allows past-denominator-shape cells in the row key, optionally on only
one axis or selected base rows. Exact fractional-linear shape updates
preserve the earlier descent if the augmented table closes. A rooted
invariant fine support and independent conditional local replay are
provided; the frozen local example has empty core, so this is not a
new interval.

### Strict safe-language enlargements near 4.30 and 4.3113

The [independently checked safe backgrounds](../../research/2026-12-26-low-union-guards/README.md)
compress two actual finite-type languages to 11 and 13 minimal absent
words and prove minimal maximum ban lengths 9 and 8. Two strict
local envelopes of unions enlarge the source languages while keeping
exact uniform caps approximately 4.300291236519 and 4.311263549480.
Independent exact guarded root bindings and local outer holes separate
abstract row obstructions from spectral gaps. Source-specific menu
splits recover 749 verified local blocks (58 previously excluded
abstract atoms in some clone), but no closed table. A sharper
rooted all-2 comparison gives further guarded candidate bands.

### Length-eleven symmetric Hazel union envelope

The [exact union envelope](../../research/2026-12-26-hazel-union-r11/README.md)
strictly contains both short Hazel variants and their reversals.
With 44 minimal absent words it has certified uniform cap
$<4.311667731$, only about $4.36\cdot10^{-8}$ above the shared
source cap. Independent literal language and cap verification,
the 81-state chart, and 62 guarded physical root bindings provide
additional candidate entries below the current connected component.
The recursive table remains unclosed.

## Density one at rational centers and uniform pressure support (2026-12-27)

For every one of the 6,184 rational centers $q$ above there exist
$C,\eta,r_0>0$ (uniform over this finite list) such that for $0<r<r_0$,
$$ |[q-r,q+r]\setminus(L_3\cap M_3)|\le C r^{1+\eta}. $$
At $q=4.1$ the stronger assertion holds for the set $3+C(2)+C(2)$
itself, with $C(2)$ the two-digit continued-fraction Cantor set.
The independent reconstruction uses the Algom–Rodriguez Hertz–Wang
renewal estimate and uniform smoothing of images of a fixed binary
Bernoulli measure. All rational return contexts, arbitrary-exterior
guards (12,695 noncentral stem sites) and nonlinear return conditions
were independently replayed. This is a bound on total missing length,
not simply on the largest hole and not a proof of interiority.
[Proof, precise external input, and exact replay](2026-12-27-density-one/README.md).

A separate direct multiple-marker counting argument, using uniform
word pressure and explicitly safe bridges, avoids the unverified
periodic trace estimates. It proves a lower power bound for the
dimension increment in terms of the Lebesgue measure of spectral
heights in each window. Uniform lower growth $d(b)-d(a)\ge c(b-a)^{3.58}$
on all sufficiently small subwindows of $[4.1,4.312]$ is equivalent to
Berstein's conjecture; on $[4.1,4.103]$ exponent $1.9$ suffices for
the corresponding interval criterion. The proof does **not** establish
those growth hypotheses. Pressure support lies in the common spectra;
the relative Hausdorff dimension of Markov heights outside that
support is at most $199/282+4/25$ in $(4.082,4.4)$, and at most
$327/500$ on $[4.1,4.103]$. No global literature record or pressure
absolute continuity is claimed.
[Proof and independent bridge/pressure checks](2026-12-27-pressure-support/proof.md).

## Limit of the long-active-word relaxed guard (2026-12-27)

In the original fixed Hazel active-edge background, an independently
checked 368-letter periodic witness has maximum within $5\times10^{-18}$
below B*, and no active run longer than ten letters. Adding any number
of forbidden words consisting entirely of at least eleven consecutive
active edges cannot remove this witness. Thus it cannot materially
improve that uniform relaxed guard. Shorter active-word restrictions
give a substantially lower conditional cap, but the corresponding
rank/closure proof is still unestablished. This is a barrier for one
guard construction, **not** a barrier for the spectral component or
all possible proof methods.
[Exact witness and proof](../../research/2026-12-27-active-run-obstruction/README.md).

## Complete denominator-300 rational family (2026-12-27)

The matched-return and density-one certificates have now been extended
to all 11,508 reduced rationals in $[4.1,4.52]$ of denominator at most 300.
All 5,324 new rows and 72 compact replacement rows are independently
checked, and all original rows are also rechecked. The uniform genuine
centered equality-fiber dimension lower bound $>1/50$ is retained.
None of these rational points can be an endpoint of a nondegenerate
gap of either classical spectrum, by the two-sided total missed-length
bound. Together with the existing common interval above 4.312 and the
exact Farey census, every gap meeting the conjectured interval has
width strictly less than $1/1188$. This does not exclude gaps accumulating
at a rational point or establish that any rational point is interior.
[Complete combined certificate and replay](2026-12-27-rational-extension/README.md).

## Quantitative criterion for upgrading density one (2026-12-27)

If the actual averaged density in the renewal construction has a Hölder
seminorm O(r^(-k)) on its ideal flat band, with k below the product of
the Hölder exponent and the established L1 approximation exponent, its
density is uniformly positive on the entire normalized annulus.
This is a conditional inclusion criterion, not a verified estimate for
the CF measure. Two explicit mixed-radix counterexamples establish why
positive L1 annulus decay, Frostman exponent >1/2, and density one with
power error at any finite rational family alone cannot yield an interval.
[Analytical proof, counterexamples, and finite-scale limit](2026-12-27-density-criterion/README.md).

## Short finite defects near the left frontier (2026-12-27)

For the restricted marked-height set with binary tails outside radius
four and at least one additional digit 3, an exact maximal model gap
contains both the present lower reach and the proposed length-ten
guard. Radius-five finite defects, when the center realizes the
Markov maximum, still exclude [4.311743,4.311746]. Exact padded
radius-five and radius-six points escape the respective model
obstructions and belong to both L and M. These are not gaps in either
classical spectrum, and no interval is added.
[Exact model definition, proof and independent matrix replays](../../research/2026-12-27-finite-defect-frontier/README.md).

## Strict projective three-ban cover and marked boundary (2026-12-28)

A full three-parameter polytope cover with strict margins uses just
2,400 rows and 4,324 bands. Two exact clipping implementations check
the whole enlarged family. Compact interior subintervals of
[6√1495/53,5/2+7√3/6] persist under small C^{1+α} perturbations of
the digit maps and small Lipschitz perturbations of the height.
A countable block family gives exact endpoints and boundary dimension
between 0.14686 and 0.14688 for the restricted marked witness set;
not gaps of the ordinary spectra.
[Proof and audit](../../research/2026-12-28-projective/README.md).

## Finite proximity, including relative scales (2026-12-28)

Exact finite directed chains with moving endpoint coordinates establish
distance to L₃∩M₃ at most 1/(2·10^13+1) throughout [4.1,4.52], and
proportional to distance from 2+√5 with factor 1/(2·10^11+1) on
[4.217,4.52]. These are not interval proofs.
[Full replays and separate bridge to old inclusion](../../research/2026-12-28-mesh/README.md).

## Four largest gaps near Hall's ray (2026-12-28)

The classical spectra have exactly four common maximal gaps of width
at least 10^-5 above 4.1. Uniqueness of Berstein's second gap as the
largest on [4.521,ν_F] resolves the stated Erazo–Matheus–Moreira
comparison. [Exact endpoints and three replays](../../research/2026-12-28-largest/README.md).

### Full bounded finite-defect models

The single-3 binary Cantor sums close the missing case in the
previous radius-four and radius-five exclusions. Two exact maximal
gaps of these full radius-limited models contain explicit common
spectral points at the next radius. They illustrate the limitation
of a bound on the defect, not genuine spectral gaps.
[Exact independent matrix checks](../../research/2026-12-28-finite-defect-full/README.md).

### Crossing and complexity criteria

The independently checked finite cuts and high-side chain classification
identify S=L' on (4.082,4.127328) and (4.216371,B1], with
B1=4.324137906377829448659064… . Conditional on a genuine gap,
the two-arm ordering and symmetry lead to an eventually exactly
linear word complexity for bounded-mark-distance subshifts.
[Proof, exclusions and independent audit](2026-12-28-crossings/README.md).

## Ordered exits on 14,526 additional bands

With the earlier arm-dimension support $S$, local Hausdorff dimension one
in either classical spectrum, and local packing dimension one in $M$,
characterize $S$ on $(4.082,4.52173)$. On the explicitly checked union
$V$ (87.5897% of the conjecture interval by length), one has
$S=L'$ and $M'=M''$. On $V\cap(M'\setminus S)$ the local Hausdorff and
packing dimensions of $M$ and $M\setminus L$ equal $d(t)$; at least one
arm is from a fixed finite list of eventually periodic arms.
These identities on bands are not new spectral inclusions.

[Proof and exact cut-tree replays](2026-12-28-ordered-bands/README.md).

## Signed normalized height and rewritable return regions (conditional)

A bounded signed normalized target is sufficient for the robust
interval transfer criterion when both widths remain comparable and
rewrites have suitable progress. A lexicographically protected maximal
prefix, or an initialization by two cycles with positive combined
weighted score per logarithmic width, prevents short paths. The
existence of such a returning region is not proved.

[Conditional proof](2026-12-28-signed-return/README.md).

## Uniform pressure laws and the dimension-function tangent at 4.1 (2026-12-29)

- [Exponential normalization and equilibrium laws](2026-12-29-periodic-normalization/README.md)
  — analytical proof, using the previously verified exact binary pressure input.
  For a fixed alphabet at caps t≥4: uniform word/scale masses, exponential
  all-length periodic normalization and open end laws, unique equilibrium
  and uniform exponential β-mixing. This includes nonsofic sublevels and
  counts period words at each origin, without a primitivity restriction.
- [Fixed-ceiling total variation and common tangent](2026-12-29-ceiling-tangent/README.md)
  — analytical proof with the first result and the verified 4.1 equality
  chart and renewal strip as dependencies. The Stieltjes variation of d
  is absolutely continuous on [4,∞), with L^p densities and local uniform
  power translation estimates for some p>1 on each fixed cap range.
  For q=4.1 and P=2d(q)−dim_H D_q>1.005,
  r^(1−P)d'(q+ru) tends in local L^p to C|u|^(P−1), C>0,
  at a positive power rate, with the same coefficient on both sides.
  Total length of plateaus in each shell r/2≤|t−q|≤r is
  O(r^(1+pξ)) for some ξ>0. No exclusion of arbitrarily thin
  plateaus, no new interior interval, and no Lean formalization.

## Cut-free exceptional dimensions (2026-12-29)

[Propagated cut-free brackets](2026-12-29-cut-free-bounds/README.md)
— computer-assisted proof with a separate dyadic verifier and pressure
bound. On J=[4.1,4.52] outside S, the maximal possible packing dimension
of a Lagrange level-set G(t) is uniformly <1/25; the exceptional
value sets (L\S)∩J and (M\S)∩J have packing dimensions <.08 and
<.714 respectively. Consequently Berstein's conjecture is equivalent
to dim_H G(t)≥1/25 for every t∈J (also with packing dimension).
This is an improved criterion, not a resolution of the conjecture.

## Positive lower slopes almost everywhere on M (2026-12-29)

[Inverse moments and pointwise positivity](2026-12-29-positive-lower-slopes/README.md)
— analytical proof with exact finite cut/fan checks, using the new
uniform periodic and fixed-ceiling results. On a compact J in
(4.082,4.52173), the two-sided lower difference quotient of d has
a finite negative moment on M∩J; its zero set there, as well as
the points failing pointwise differentiability/positivity, lie in
a set of Hausdorff dimension <1. The same inverse-moment estimate
holds for d′ on M∩J. In particular Berstein is equivalent to
ordinary Lebesgue-a.e. positivity of d′ on the **whole** [4.1,4.52],
or a finite inverse-derivative moment on that whole interval.
The theorem proves the M-restricted condition only and does not
establish ambient positivity, exclude gaps, or settle Berstein.

## Scattered values and the perfect kernel of M (global)

[Analytical proof](2026-12-29-global-scattered/README.md).
At each point outside the perfect kernel K of the Markov spectrum,
there are finitely many real biquadratic fields whose union contains
all the nearby Markov values. Each such value admits a centered
representation with two eventually periodic CF arms; if it is in L
it admits a periodic realization. Moreover every point of M outside K
has finite Cantor–Bendixson rank: M^(omega)=K. This requires no finite
period cutoff and does not prove M'=M''. No novelty claim is made.

## Boundary fibers and near-identity projective returns

[Independent analytical and numerical audits](2026-12-29-boundary-diagonal/README.md).
The stable-band transfer hypothesis H is equivalent to a self-contact
neighborhood of identity and a uniform dimension drop in contact
tubes for displacing maps. H itself is still unresolved. In the
three-ban language a simultaneous exact cut bounds removable height
fibers in Assouad dimension by .2199999. This gives sharp local
central-height mobility around the marked fibers at 4.1 and 4.3,
subject to a larger remote height ceiling. The common-prefix renewal
law gives restricted mixed families with ordinary dimension 2δ<1
but quasi-Assouad dimension 1. A separate scalar-renewal quadratic
return construction yields many approximate pairs at a power-improved
scale, with growing rescaled coefficient distance; it is not a stable
intersection proof. No new classical interval or gap.

## Short-period departures and the remaining derived-set region

[Period-16 proof and reduction](2026-12-29-departures/README.md),
[period-18 extension](2026-12-29-departures18/README.md), and
[sharper graph criterion](2026-12-29-departures/sharp-graph-obstructions.md).
Both directional departure costs agree with all-2-padded departure
infima through least period 18; the one-parity maxima in the hard
band admit strict descent. A possible L'\S point requires a branching
nonprincipal SCC with only longer periods. A possible M'\M'' point
instead requires a long simple through-SCC or a long simple one-parity
periodic maximum at that height. Separate global algebraic constraints
are in the [scattered-spectrum theorem](2026-12-29-global-scattered/README.md).

[Long-period separator refinement](2026-12-29-deep-bands/README.md)
adds 27 verified disjoint bands to the prior ordered-exit set, with
total width .000058895056 newly verified. In intersection with
[4.1,4.52], the covered parameter-band fraction is now 87.603725%.
These are regions with the two local derived-set identities, not
regions of spectral interval inclusion. The ablation shows that
period length 42 was a limiting factor for a specific missed band;
long periods up to 76 resolve it by the same mechanism.

[Sharper 4.1 arm pressure bracket](../../research/2026-12-29-410-pressure/README.md)
— from two independent residual calculations on the exact inner
and necessary sublevel languages:
0.65089408 < d(4.1) < 0.65089529, which in the common tangent theorem
gives 1.0572943152062 < P < 1.05729673520621. This is not interval
inclusion or exclusion of gaps near 4.1.

## Local dimension from finite components and more ordered-exit bands (2026-12-30)

[Analytical local-dimension formulas and one-ended approximation criterion](2026-12-30-local-dimension/README.md)
give the classical exact-level formula for local dimension of L and
a target-specific equivalence with the closure of one-ended
approximations. The condition needed for the whole target is not proved.

[4,464 additional ordered-exit bands](../../research/2026-12-30-greedy-reviewed/README.md)
were independently replayed. In combination with existing main bands,
the verified range for S=L' and M'=M'' has length
0.367967171407121116 inside [4.1,4.52]. All components of its
complement have length less than 10^-5. This is a local-structure
statement, not an interval inclusion or a gap-width bound for M.

## Signed backgrounds and relative stable-contact tests (2026-12-30)

[Signed nearest-integer optimization](../../research/2026-12-30-nearest/audit/review.md)
provides seven optimal signed finite-window backgrounds, exact ordinary
conversion and safe ordinary outer languages. Their application to
interior construction is conditional. Ordinary intact tail thickness
bounds do not exclude stable interval sums.

[Projective duality and one normalized sum limit](../../research/2026-12-30-duality-reviewed/README.md)
prove equivalent forms of the cp35 hypothesis H, including a relative
nonmeagre test and b_*>0. Two exact outer unions give
0<=b_*<=0.000316333722856. The positive lower bound remains open.

## Upper-range common interiors and accumulation (2026-12-30)

[Projection and two-peak padded maxima theorem](../../research/2026-12-30-interiors/README.md)
establishes every finite all-2-padded maximum in (4.4,5) as an
interior point, and S=L'=closure(int L)=closure(int M),
common interiors and M'=M'' on (b,4.528), with b the exact verified
Window lower reach. Positive-dimensional sets within each left
neighborhood of ν and ν_F are two-sided accumulation points of
common interval components and true gaps; ν_F is the **left**
Freiman-gap endpoint, not c_F. The boundary union on [b,∞) has
upper box dimension <1. The positive dimension input is explicitly
attributed to Erazo–Matheus–Moreira. No new endpoint or 4.1 claim.

## Moving ceilings and one-parity low blocks (2026-12-30)

[Reflection and low-parity certificate](2026-12-30-reflection/README.md)
gives equivalent forms of membership in S on [4.1,4.52]:
a Lagrange expansion with density-one digit 2, or one with
arbitrarily long blocks where one parity has heights at most
t−10^-4. A dense subset with this property suffices for the
conjecture. The independent exact 334-cycle classification
restricts rational left gap endpoints satisfying both low-tail
hypotheses to six necessary windows. It establishes no gap or
new interval.

## Dimension plateau endpoint phase laws (2026-12-30)

[Left endpoint law](2026-12-30-plateau-left-law/README.md)
describes the asymptotic power r^(2d(t)) multiplied by a positive
continuous log-phase coefficient, with a power remainder and
an L^p derivative profile. For quadratic t the coefficient is
periodic, while for degree four it is nonperiodic and has
two-sided dilation deviations. This is a necessary property of
a plateau endpoint, with no assertion that any particular gap
exists.

## Fixed-source H2 fiber obstruction (1 January 2027)

For the explicit 33-forbidden-word language, the sum of 3 and the
two continued-fraction cylinders with outward prefixes 1231 and
111111231222312113 excludes the closed rational interval
[4.31161631615486877496, 4.31161631615486877504].
The proof exhausts the entire legal infinite-pair frontier using
two independent exact outer-hull checks. Rewinding all eleven variable
left digits to root 1231 is insufficient while keeping the long right
prefix. This is a failure of this particular source, not a gap in the
classical spectra: the interval already lies in the established
component. [Theorem, language binding and independent replays](../../research/2027-01-01-h2-fixed-right-fiber/README.md).

## Restricted Hall-presentation obstruction for short return languages (2027-01-02)

[Exact sibling-leaf criterion](../../research/2027-01-02-hall-sibling-obstruction/README.md)
excludes every whole-first-return-cylinder binary Hall grouping
of any subset of the 58-return 220-block and 12-return 222-block
menus with at least two leaves. The respective optimistic
maximal smaller child-hull/gap ratios are <0.165 and <0.823,
even optimizing each side separately over past shapes in [0,1].
Two independently implemented rational checks agree. By stripping a
common return prefix, the bounds hold for any disjoint pair of whole
composite return cylinders and exclude every finite prefix-free
composite menu, with no bound on word lengths. The same
record independently excludes a last-return-labelled fixed-cell
chart at Q16/Z2048. These statements do not bound arbitrary
Cantor thickness, exclude presentations cutting inside return
cylinders, or assert any classical spectral gap.

## Universal ternary-tail Newhouse thickness bound (2027-01-02)

[Elementary extremal-gap proof](../../research/2027-01-02-ternary-thickness/README.md)
shows every nondegenerate compact subset of the ordinary ternary
continued-fraction Cantor set, also after any CF past-coordinate
transformation with shape in [0,1], has an actual bounded gap
with smaller extremal-side-hull/gap ratio at most
21931/24725 < .887. Thus every Cantor subset has Newhouse
thickness bounded by that constant, uniformly over arbitrary
forbidden-word restrictions. The product-thickness sufficient
criterion is unavailable for two such physical tails, including
the still-unsolved Markov sublevel below 4.4 in Berstein's interval.
No conclusion of empty sum interior or a classical gap follows.
