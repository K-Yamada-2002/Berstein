# Periodic maxima, departures and approach from below

Independent review of the fixed owner PR #152
[departure package at 40bb604eae8413dd22000acd289b07516386ddad](https://github.com/K-Yamada-2002/Berstein/tree/40bb604eae8413dd22000acd289b07516386ddad/research/2026-12-28-departures).
All three source checkers and receipts in this directory were freshly
replayed using a clean owner checkout. The scope is the following
explicit claims. No ordinary spectral gap or included interval is
claimed by the periodic-orbit obstruction.

For a bilateral word $v$ on positive digits write $h_i(v)$ for
its Perron height and $H(v)=\sup_i h_i(v)$. Let $w^\mathbb{Z}$
be a primitive periodic word of least period $n$, maximum $b$, and
let $D_+(w)$ be the infimum of $H$ among right departures, i.e. words
agreeing with some phase of this orbit on a left half-line and then
differing. Let $P_+(w)$ be that infimum with a right tail eventually
all 2s, and define $D_-,P_-$ by reversal. The $D$ infima are
minima: align the first mismatch, take a bounded-height sequence,
use finitely many phases and the compact alphabet at that height, and
pass to a convergent subsequence. The mismatch survives and each fixed
height is continuous.

## 1. General three-site obstruction, no period bound

Suppose $u,v$ have digits at most $m$ and agree on a segment
containing positions $i<j<k$, both $j-i,k-j$ odd. At a position
$r$ let $L_r,R_r$ be the changes in the left/right fractional
arms. Across a common digit the difference in the propagated arm
reverses sign and contracts by at most
$\rho=(1+1/(m+1))^{-2}$, by subtracting $F_d(x)=1/(d+x)$ at the two
arguments, each at least $1/(m+1)$. Thus
$$
 \max_{r\in\{i,j,k\}}(h_r(v)-h_r(u))
       \ge (1-\rho)\max(|L_j|,|R_j|).
$$
Indeed, by reversal suppose $|L_j|=D\ge |R_j|$. If $L_j<0$,
the increase at $i$ is at least $(1/\rho-\rho)D$. If $L_j\ge0$
and $R_j\ge-\rho D$, use $j$; otherwise $R_k>D$ and
$L_k\ge-\rho D$. This also gives a stability estimate: when the
three heights of $u$ are at least $t-\varepsilon$, the two arms
of every $v\in X_t$ at $j$ differ by at most
$\varepsilon/(1-\rho)$. In particular three alternating maxima force
a singleton cylinder in that sublevel.

Apply this to a periodic word of maximum $b\in[4.1,4.312]$ with
maximizing positions of both parities. Put $p=n$ if $n$ is even,
$p=2n$ otherwise, and $T=\operatorname{tr}\prod_{\ell=0}^{p-1}
\begin{pmatrix}u_\ell&1\\1&0\end{pmatrix}$. If another bilateral word
matches $2n$ digits (even $n$) or $3n$ digits (odd $n$), but
is not the aligned periodic orbit, then
$$
                         H(v)\ge b+\frac9{2000T^2}.
$$
To check constants, if $H(v)>4.35$ this is immediate. Otherwise both
words are ternary (a 4 would force height at least 4.4). At the end
of the agreement before the first right mismatch take alternating
maxima: even $n$, two opposite parities in the last $n$ positions
and one before them; odd $n$, three occurrences of the same phase.
At most $p-1$ common digits follow the middle maximum before the
mismatch. If the mismatch is on the left, reverse; trace is unchanged.
First-digit ternary hulls in [.263,.792] are separated by more than
$1/20$. The common prefix to the mismatch has continuant $q\le T$
(by completing it to a full rotation), and its map's derivative
magnitude on [0,1] is at least $1/(4q^2)$. Thus the right arm change
at the middle maximum is at least $1/(80T^2)$. The three-site
inequality with $\rho=16/25$ gives the claimed increase. It applies
at every period length, and at arbitrarily long finite mismatches
in a one-sided sequence by a bilateral limit. It **does not** exclude
other representations at the same numerical height which avoid those
matches.

## 2. Strict cuts for the one-parity cases through period 16

For even period, at a cut test the last full period and the finite
new suffix followed by all 2s. If every tested height is strictly
below $b$, then every earlier height is also strictly below $b$:
the altered right arm at any older phase is obtained by iterating the
full even-period map, an increasing contraction with the original
arm as fixed point. It stays between the nearest altered and original
arm, strictly at original maxima; the opposite arm is unchanged.
The supremum is $b$ by convergence toward the periodic end.

The finite check finds such a strict cut in every orientation of
every one-parity case of least period at most 16 with maximum in
$[4.1,4.312]$. Odd periods automatically have both parities.
The main checker enumerates strictly least primitive ternary
rotations (completeness by the exact periodic-word count
$\sum_{d\mid n}dN_d=3^n$). The independent parity checker enumerates
strictly greatest rotations beginning with 3 and uses the identity
$$
       h_i=\frac{\sqrt{\tau^2-4(-1)^n}}{q_i},
$$
where $\tau$ is the period matrix trace and $q_i$ the continuant of
the other $n-1$ digits in rotation order. To see it, the two real
fixed points of the period map on the complete quotient have
difference $\sqrt{\tau^2-4\det}/q_i$; the smaller is minus the
backward fractional arm by reversal of the inverse digit steps.
This gives exact parity and cap comparisons by integer squares,
not approximated ties. With the maximum's lower endpoint as cap,
the independent checker evaluates all last-period 3 sites with
outward dyadic enclosures of their two arms, checking each phase
for an all-2 cut and then optional one-digit suffix. Both checks
match all counts; only the two oriented periods
`3222231122231221` and `3322213223122221` require one additional 1
(the latter checker also excludes all plain all-2 cuts for those two).
There are 1,136,200 one-parity and 399,059 both-parity primitive
rotation classes in the band, **not distinct numerical heights**.

Choose left and right strict cuts independently on the periodic
orbit, then join their phases by arbitrarily many full periods
and pad both ends by all 2s. At maximizing phases each arm
perturbation is strictly downward, as in its respective one-sided
cut; other phases have uniform positive slack once the farther
boundary is sufficiently distant. Thus the resulting actual
maxima $b_N<b$ tend to $b$, and lie in $S$ by the
[verified all-2 padded characterization](../2026-12-28-component-refinement/proof.md).
In particular $b\in S$ and cannot be a right endpoint of an open
gap in either spectrum. This is accumulation from below, not an
open interval. The original
[descent proof](https://github.com/K-Yamada-2002/Berstein/blob/40bb604eae8413dd22000acd289b07516386ddad/research/2026-12-28-departures/descent.md)
also gives a two-sided quantitative rate: complete-period fractional
maps have determinant 1 and attracting eigenvalue multiplier
$r=\Lambda^{-2}$. The cross-ratio of their two fixed points
conjugates each iterate to multiplication by $r$. At any maximum
the deficit is $Ar^j+Br^{N-j}+O(r^{2j}+r^{2(N-j)})$ with positive
coefficients; the minimizing copy has $j-N/2=O(1)$, since individual
deficits are uniformly comparable to their indicated powers.
Minimizing over finitely many offsets and phases (separately for
each parity of $N$) gives
$b-b_N=c_{N\bmod2}\Lambda^{-N}+O(\Lambda^{-2N})$, $c_0,c_1>0$.

## 3. Equality of departure costs through period 16

For every primitive period of length at most 16 and every real
$t\in[4.1,4.312]$ we obtain
$$
                          D_+(w)\le t\iff P_+(w)\le t,
$$
and similarly left. The reverse implication is by inclusion and
existence of the $D$ minimum. The forward implication:
if two different continuations at the first mismatch are legal,
one is the old periodic tail and one the departure. A separator
fraction weakly between them, approximable by eventually-2 tails
with all new heights $\le t$, suffices. Old sites have intermediate
coefficients by monotonicity of every intervening fraction map.
Uniform contraction bounds their change for the padded approximation
by a quantity tending to zero (including all preserved sites).
Thus the padded departure cost is $\le t$ as an infimum. Unless
the old period is all 2s, every eventual-2 approximation differs
from it; all binary cases admit direct cuts at heights below 4.

The 1/3 split uses the constant-2 separator. For adjacent splits
outside [4.127328,4.216371] use the
[verified short-past menu](../2026-12-28-crossings/separators.md):
the exceptional upper periodic orbit has height $5\sqrt{629}/29>4.312$
and the upper threshold $B_1>4.312$.
Within that hard band the computation runs over a closed continuum
of thresholds. Initialize each incoming past by at least 52 periodic
digits; retain at least the last full even period of old height
conditions. A direct sufficient cut tested at $a$ handles all
larger caps for which the old orbit is admissible, by monotonicity
and the same increasing-period contraction as above. Otherwise
subdivide closed threshold bands, using lower cap $a$ for sufficient
guard tests and upper cap $b+10^{-18}$ for necessary tests. Every
phase and adjacent first-mismatch alternative is tested.

The necessary and sufficient reciprocal interval rules are exactly
those detailed in the [ordered-band proof](../2026-12-28-ordered-bands/proof.md)
and [cut-free bracket review](../2026-12-29-cut-free-bounds/README.md).
For a given side, find the first feasible finite prefix in alternating
fractional order; if none, that side cannot occur. A found prefix
is not assumed to be realizable. Seek an eventually periodic bound
$ap^\infty$ (even period $p$) agreeing with the chosen prefix
after discarding its final lookahead digits. All earlier preferred
digits are impossible through the finite search horizon. For later
positions, initialize an outward state with at least $R$ preceding
periodic digits from free hulls, test every improving digit and every
phase with finite lookahead: absence of every improvement proves
a weak infinite order bound. In one of the two adjacent cylinders
this lies between the actual tails (even if it equals one of them).

Safety of the padded family $aBp^mBe2^\infty$, $m\ge0$, where
$B$ is a power of $p$ of length at least $R$, is checked
in its three pieces: initial $aB$ with actual backward past and a
free periodic-context right hull, a whole middle period with periodic
contexts on both sides, and the final $Be$ with periodic left hull
and eventual 2 tail. Every site of every repetition is covered.
The main checker uses outward height sums and inner interval search
for an additional ending; the finer Python checker uses inner
reciprocal propagation for the whole three-piece guards, with exact
integers of denominator $10^{60}$. Therefore both proof modes
guarantee all new heights below the lower cap. All pruning is by
necessary empty interval/finite exhaustion; an unsuccessful search
causes threshold subdivision or deferral, never an exclusion.

The C++ pass deferred 35 complete words for independent finer Python
arithmetic. The Python pass restarts each of the whole words, not just
the last failed branch, and all pass (365 visits, 341 proven bounds,
largest periodic bound length 208). Two checkers use different
precision (C++ $10^{18}$, Python $10^{60}$); signed int128 bounds
for the C++ reciprocal products are below $4\cdot10^{36}$.
The original exact word and deferral receipts match.

## 4. Consequences for the structure off the support

Put $C(w)=\max(D_+(w),D_-(w))$. Whenever $C(w)\in[4.1,4.312]$
and $n\le16$, it is the minimum Lagrange constant of an expansion
having unbounded finite maximal matches of this period, with a
mismatch on each side rather than an infinite match. Indeed the
two boundary bilateral limits give departures whose maxima are
no greater than the limsup. Long overlaps of two maximal matches
of this primitive orbit lock their phases; one can select disjoint
unbounded matches with boundaries tending to infinity. Conversely
join padded departures of cost at most $C+\varepsilon$ on their
periodic sides, with the periodic middle tending to infinity.
Comparison to the nearer boundary model controls every height up
to $o(1)$; mismatches and a site within $\varepsilon$ of $C$
are preserved. This gives two-sided all-2 padded maxima tending
to $C$, so $C\in S$. Concatenate the padded words with errors
tending to zero and increasingly long 2 buffers to attain the same
limsup and unbounded matches.

A further structural consequence is that on [4.1,4.312] outside $S$
there is a finite outer graph with principal maximum below the given
$t$, in which every nonprincipal recurrent SCC containing a
least-period-at-most-16 orbit is a simple cycle. Here use the
already verified exceptional packing bound $<1$ and closedness
of $M$: choose a cap $u>t$ arbitrarily close, in the open
complement of $M$, still below 4.312 (the interval #164 already
covers the remaining upper part). Enlarge the overlap radius until
$[u,u+e_k]\cap M=\varnothing$. Every bilateral path has maximum
in $M$ at most $u+e_k$, hence below $u$ by a fixed positive
distance. Thus this particular graph's full shift equals $X_u$.
The principal maximum stays below $t$ by the earlier nesting proof.
If a nonprincipal SCC containing the short periodic orbit is
nonsimple, there are departures from the orbit in BOTH directions
within the SCC, with heights at most some $t_0<u$ (increase
$t_0$ to at least $t$ if needed). Departure cost equality gives
paths to the all-2 cycle in those directions with actual height
strictly below $u$. Thus the period is principal, contradiction.
This restricts the **lengths** of all periods in any surviving
nonsimple nonprincipal SCC of this chosen graph; it does not exclude
nonsimple SCCs consisting entirely of long periods.

## Fresh verification

From this directory:

~~~sh
set -eo pipefail
w=$(mktemp -d)
for name in check parity; do
  g++ -std=c++17 -O3 -Wall -Wextra "$name.cpp" -o "$w/$name"
done
"$w/check" > "$w/cases.txt"
diff -u cases.txt "$w/cases.txt"
python3 -BS fine.py < "$w/cases.txt" | diff -u fine.txt -
"$w/parity" | diff -u parity.txt -
~~~

Fresh wall times were 54.475 s (main), 5.070 s (fine) and 4.742 s
(independent parity). Every result was byte-identical to its receipt.
The analytic passages and finite-to-infinite conditions were reviewed
separately. No Lean formalization and no new interval/gap claim.
