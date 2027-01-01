# Rational heights and equality fibers

[Theory index](../README.md)

For classical bilateral continued-fraction words let $\lambda_i$ denote the
Perron height and $H=\sup_i\lambda_i$. Write $D_q$ for the left fractional
tails of all words with $\lambda_0=q=H$. The associated two-arm equality
fiber can also be studied in a regular outer language without imposing
every noncentral height constraint. These sets must be distinguished.

## General rational-sum automaton (analytical)

For two finite-state safety languages of bounded positive continued-fraction
digits and their tail-value sets $K_1,K_2$, rational $s=p/n$ admits an exact
finite asynchronous digit automaton for
$G_s=\{(x,y)\in K_1\times K_2:x+y=s\}$. A balanced read policy bounds
the integral bilinear coefficients by $O(n)$, yielding a polynomial state
bound (degree at most four, times the language state counts).
Consequences:

- rational membership in $K_1+K_2$ is decidable by cycle reachability;
- quadratic irrational pairs are dense in a nonempty fiber;
- finite recurrent branching determines countability versus positive Hausdorff dimension;
- a computable constant gives Lipschitz proximity to the exact fiber
  (or a positive separation bound when it is empty).

[Proof and independent exact examples](../../research/2026-12-25-general-rational-fiber/README.md).
This concerns sums of regular CF Cantor sets, not unconditional membership in $M$.

## Finite-state obstruction at irrational sums (analytical)

For irrational $s$, exact unimodular projective residual matrices cannot
recur after any nonempty paired digit extension. More generally, any finite
asynchronous paired-word graph whose every admissible infinite output has
sum $s$ produces only finitely many distinct pairs, all eventually periodic
in both arms. For algebraic irrational $s$, the real residual can stay
bounded under balanced reads while the conjugate bottom-right entry grows
exponentially. This contrasts with the rational automaton and does not rule
out interval-cover certificates or large irrational fibers themselves.

[Proof, scope and independent algebraic checks](2026-12-31-irrational-fibers/README.md).

## Arithmetic of finite constant tails and a high-denominator fiber (analytical and computer-assisted)

A rational exact marked height with both tails eventually constant 2
has reduced denominator divisible only by odd primes congruent to 1 or
7 modulo 8, with 2-adic valuation at most one. Eventual constants 1 or 3
have odd primitive norms, and different constant-tail fields cannot
cancel. In particular $4.1001=41001/10000$ cannot be the global maximum
of any bilateral finite defect padded by constants in {1,2,3}.
Nevertheless a certified two-return rational fiber constructs a Cantor
set K of dimension >1/11388 with $4.1001+(K-K)\subset S\subset L\cap M$;
this exact level is accumulated from both sides. The contrast is between
exact representation and closure, not a spectrum gap.

Exact conjugate-pair matching certifies 68,880 different rational marked
all-2 padded maxima in [4.1,4.31135], including an explicit unbounded-
denominator family with short arms $11\,3^n31$ and $11\,3^n23$, which
approaches $(16-\sqrt{13})/3$ from both sides. No interval claim follows.

[Paired-return proof and audits](../../research/2026-12-31-rational-41001/README.md) ·
[Constant-tail arithmetic, infinite families and point certificates](../../research/2026-12-31-constant-tail-arithmetic/README.md).

## Strict rational generators (analytical)

A rational marked Markov witness whose noncentral heights are uniformly
strictly lower can be approximated, preserving any prescribed finite
central word, by a witness with both arms eventually periodic and a
positive noncentral margin. Rational nonmembership in the classical Markov
spectrum is semidecidable by refining necessary finite windows and applying
the rational equality algorithm. Dovetailing decides the promised
alternatives outside $M$ versus a finite-escape witness, not all rational
membership in $M$ or $L$.

[Proof](../../research/2026-12-25-strict-rational-certificate/README.md).

## Exact marked spectral fibers (computer-assisted)

For all classical marked witnesses, rather than one entrance or fixed
background language:

| Level $q$ | Established bounds on $D_q$ | Proof and replay |
| ---: | --- | --- |
| 4.1 | $0.244<\dim_H D_q\le\overline{\dim}_B D_q<0.245$ | [4.1](../../research/2026-12-25-fiber-410/README.md) |
| 4.3 | $0.315<\dim_H D_q\le\overline{\dim}_B D_q<0.317$ | [4.3](../../research/2026-12-25-fiber-430/README.md) |
| All 25 reduced rationals in $[4.29,4.31189]$ of denominator $\le60$ | $\overline{\dim}_B D_q<0.46$ | [Survey](../../research/2026-12-25-fiber-survey/README.md) |

The upper estimates apply necessary bans to outer equality fibers and
bound their pressure. The lower estimates use safe inner languages and
check all noncentral heights; the 4.1 lower construction also allows
Lagrange realization by padding. Two independent exact graph/pressure
implementations are recorded. Recombining only arms at the *same exact
height* has upper box dimension less than one in these cases; this does
not exclude intervals formed from different representations at nearby
heights.

## Robustness near a rational height (computer-assisted)

At 4.3 the outer equality fiber for 137 audited necessary bans has an
explicit Lipschitz proximity constant $C<7.74\times10^9$. All actual
near-height witnesses under the stated guard have their arms within
$O(r)$ of that outer fiber, whose upper box dimension is less than
0.317. This gives a cover of the possible arms by $O(r^{-0.317})$
intervals of length $O(r)$, not a conclusion about the measure of
the projected height axis.

[Proximity proof and exact graph replay](../../research/2026-12-25-rational-proximity/README.md).

## Full marked fiber and sharp two-sided increment order at 4.3

The entire classical marked fiber $D_{4.3}$ is Ahlfors regular with
$0.316859440881258<\dim_H D_{4.3}<0.316859440881259$. Mixed exact
arms retain a uniform strict noncentral bound. The nearby marked
sublevel pairs are within $O(r)$ of this exact fiber. Both one-sided
dimension increments based at 4.3 are comparable to
$r^{2d(4.3)-\dim_H D_{4.3}}$; the exponent is in
$(1.048303399118741,1.048308519118742)$. In particular $d'(4.3)=0$,
with nonzero variation on each side. These are not interval or gap
exclusion results.

[Proof, exact graph and pressure certificates, independent replay](../../research/2026-12-28-rational-variation/README.md).

## General rational marked fibers and strict return approximation (analytical)

For a rational level $q$, the actual marked fiber and its subset with
uniformly strictly lower heights away from the mark have equal Hausdorff
dimension; this is also the Assouad dimension of the actual fiber.
The same dimension controls local approximate-fiber covering numbers up
to any positive exponent loss. If positive, it is approached from below
by uniform strict, freely concatenable return families. In particular
the dimension is lower semicomputable. This is not a membership
decision, nor does it prove interval inclusion.

[Proof and scoped analytical review](../../research/2026-12-28-rational-dimension/README.md).

For rational $q\in(4,4.4)$ the grid inequality further gives
$d(q+r)-d(q),d(q)-d(q-r)=O_\eta(r^{2d(q)-\dim_H D_q-\eta})$
for every $\eta>0$. In particular if $2d(q)-\dim_H D_q>1$ then
$d'(q)=0$. [Corollary](../../research/2026-12-28-rational-dimension/variation.md).

## Rational support tests and binary traces

Off $S$ in the verified ordered bands, every centered representation
has one arm from a fixed finite list, so the exact fiber is finite and
the nearby marked fiber has uniformly bounded covering numbers at its
tolerance scale. Positive marked-fiber dimension implies support
membership on those bands; dimension above .06 suffices on all
$[4.1,4.52]$. Rational $L$ values in the bands belong to $S$.
The [conditional decision procedure](2026-12-28-rational-support/proof.md)
decides rational $M$ membership under the stated promise.

At arbitrary precision near a point in the binary sum
$B=3+C_2+C_2$ in $(4.082,4.52173)$ there is a rational $r$ with a
positive-dimensional strict fiber and a compact positive-dimensional
$K$ satisfying $r+K-K\subset S$. Below 4.4 the construction stays
inside $B$. No interval in $B$ or density in the entire $S$ follows.

[Proof and exact examples](2026-12-28-rational-support/README.md).

## Rational traces in the ternary one-ban sum

Positive-dimensional strict rational marked fibers are relatively
dense in $3+C_{\neg131}+C_{\neg131}$ on $(4.25,4.52173)$, where
the two ternary arms avoid 131. The construction is at arbitrary
precision of an already represented height; it does not establish
interiority of this sum. The finer local mesh implies such a rational
point in every open window of width >2/(2·10^14+1) contained in
[4.31,4.311783].

[Proof and exact seam checks](2026-12-28-ternary-traces/README.md).

## Signed narrow-window rational families and Farey neighbors

For every reduced rational $q\in[4.1,4.52]$ of denominator at most
300 (11,508 cases), both intervals of radius $R^{1+\beta}$ centered
at $q\pm R$ contain $\gg R^{-1/50}$ distinct rational heights in
$L_3\cap M_3$ for all sufficiently small $R$ and a suitable $\beta>0$.
Their denominators are comparable to $1/R$. At 15,154 signed base
cases (8,768 distinct bases, 6,386 with both signs), arbitrarily
close strict rational heights can in addition be chosen as Farey
neighbors, with $|h-q|=1/(\operatorname{den}(q)\operatorname{den}(h))$.
These are density/counting assertions, not interval inclusion.
[Proof, independent audits, and witnesses](2026-12-29-rational-farey/README.md).

## Short paired returns and unbounded eventual-period budgets (1 January 2027)

At the exact level $t=41001/10000$, five paired returns of length
22, 34, 40, 44 and 48 on each arm yield a compact Cantor set $K$
with $\dim_H K>1/34$ and $t+K-K\subset S\subset L_3\cap M_3$.
The initial fixed preperiods had lengths 7,518 and 7,490;
[exact residual-path shortcuts](../../research/2027-01-01-rational-stem-shortcuts/README.md)
reduce them to 153 and 145. A richer finite family of 7,413 paired
returns (26–88 digits), with stems 166 and 157, proves the stronger
strict bound $\dim_H K>1/12$. [Literal finite family and dual exact audits](../../research/2027-01-01-rich-rational-returns/README.md).
These are constructive lower bounds, not the physical interval width. [Proof, literal certificate, and two independent exact audits](../../research/2027-01-01-short-rational-fiber/README.md).

For every integer $P\ge1$, every open subinterval of the established
interval below 4.4 contains rational heights for which no bilateral
eventually periodic Markov witness can have both minimal eventual
periods at most $P$, irrespective of finite stem lengths. The
primitive quadratic discriminant is unchanged by integral unimodular
fractional-linear maps, and a nonsplit prime gives a denominator
valuation obstruction. Explicit exact examples through $P=12$;
at $t=4.1001$ both periods cannot be at most 4.
[Analytical proof and independent finite checks](../../research/2027-01-01-eventual-period-obstruction/README.md).

## Short entrances, finite rational grid, and exact residual transfer

At 4.1002 a literal paired-return family from stems of lengths 5 and 6
gives a compact Cantor set K with Hausdorff dimension >1/10,
t+K−K ⊂ S and diam(K−K) ≥ 3.75190×10⁻⁵
(up to the displayed inward rounding). At exact 4.1 a separate
66-loop, five-digit-stem construction gives dim_H K >1/5 and
diam(K−K) ≥ 6.24568×10⁻⁴, not a better dimension bound for the full
marked fiber than the earlier 0.244.
[4.1002](../../research/2027-01-01-level-41002/README.md) ·
[4.1](../../research/2027-01-01-level-410/README.md).

The same five-ban guarded language yields exact fibers with
dim_H K_k >1/25 at all eleven t_k=4.1+k/5000, 0≤k≤10.
If two primitive bilinear tail residuals and ordinary suffix-state
pairs agree up to sign and simultaneous arm swap, a whole matched
return family transfers, preserving Hausdorff dimension after the
bi-Lipschitz stem maps. The 4.1014/4.1018 pair reuses 10,723 literal
return pairs after transposing. Stem-specific guards must still be
verified. For 89 certified ordered cross rectangles,
t_j+K_i−K_j ⊂ S. Exact mixed-arm witnesses give a maximal
chain step below 0.000148029712 in [4.1,4.102]; a gap of the
restricted finite-family model does not establish a gap of M or L.
[Proof, certificates and exact replays](../../research/2027-01-01-grid-residual/README.md).

### Refined targeted rational fibers within the restricted-model hole

At 775/189 and 857/209 new short guarded entrances give compact
Cantor sets K_t with dimension >1/8 and t+K_t−K_t ⊂ S. These
are already known exact rational heights, but the new physical
difference-set diameters are much larger than those of the original
small six-return-prefixed constructions.

With the eleven-grid families, 129 safe ordered products give
at least 12,748 distinct actual points and a maximal witness-chain
step <0.000098379093 in [4.1,4.102]. The point-only control (adding
just the two known rational heights) has step about 0.000124597791.
The largest remaining hole of the restricted outer model is
(4.101501104,4.101599482); it is not a genuine spectral gap.
[Exact fiber and mesh proofs, controls, reproducible archive](../../research/2027-01-01-restricted-hole-extension/README.md).

### Full marked fiber at 4.2 (1 January 2027)

[Exact proof, independent pressure policies and replay](../../research/2027-01-01-fiber-420/README.md):
for the full classical exact marked fiber \(D_{4.2}\) and its strict
subfiber \(D^*_{4.2}\), 
\(0.441<\dim_H D^*_{4.2}\le\dim_H D_{4.2}\le
\overline{\dim}_B D_{4.2}<0.442\).
The set of heights obtained by arbitrary recombination of arms of
exact marked 4.2 witnesses has upper box dimension below 0.884 and
cannot contain a nondegenerate interval, even without checking the
recombined noncentral heights. This does not exclude other interval
constructions or assert a spectral gap.

Two analytical corollaries of the 4.2 exact upper pressure theorem
and the earlier 4.218 ceiling: [uniform local covering at 4.2 and
narrow arm perturbations](../../research/2027-01-01-fiber-420/local-cover.md),
and [Lebesgue-a.e. marked-fiber bound 0.358 near 4.2](../../research/2027-01-01-fiber-420-exceptional/README.md).
Both are separate from the unrestricted interval question.

### Short guarded rational fibers near 4.1 (1 January 2027)

[Complete exact construction, graph pressure and rigidity proofs](../../research/2027-01-01-rational-fiber-410/README.md):
all 30 reduced denominator≤220 rational centers in [4.1,4.102]
have explicit strict compact fiber difference sets with a
left-arm Hausdorff-dimension lower bound >1/7. Finite matched
graph pressure uses the invertible residual to transfer
right-branch separation, rather than enumerating all first
returns. Exact paired-return reuse is rigid up to scalar.
Independently checked finite-family witness meshes and two
new rational centers in a restricted-model hole are not
classical gap or interval results.
