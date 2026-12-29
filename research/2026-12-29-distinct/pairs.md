# Distinct periodic and rational values in the same neighborhood

Write $I,J,S,d$ as in [the counts](spectrum.md).
Say a pair of numbers $(m,r)$ qualifies at size $T$ if it
comes from [one marked word](codes.md) with $k=3$, (1),
(2), $N\le T$, periodic maximum $m$ unique in one period,
and both $m,r\in S\cap L\cap M$. Require also the conclusion
(5) for $r$, with $b_*=4$ or with $b_*=3$ when using only
ternary words. For an open interval $O$ let $B(O,T)$ be
the maximum number of such pairs, with both entries in $O$,
all the $m$ distinct and all the $r$ distinct. Either sign
of $m-r$ can be prescribed throughout. We use $O$ relatively
compact in $I$.

## Local law

At each $t\in J$ there is $u\in I$ at distance
$<5\cdot10^{-14}$ from $t$ such that
$$
 \begin{aligned}
 \lim_{\epsilon\downarrow0}\liminf_{T\to\infty}
       \frac{\log B((u-\epsilon,u+\epsilon),T)}{\log T}
 &= \lim_{\epsilon\downarrow0}\limsup_{T\to\infty}
       \frac{\log B((u-\epsilon,u+\epsilon),T)}{\log T}\\
 &=2d(u).                                                       \tag{30}
 \end{aligned}
$$
We can take $u=t$ on the entire known overlap
$[b,4.52]$ with
[$b=4.3115523604260483405\ldots$](../2026-12-29-window/README.md).
More generally the **same** conclusion holds on $[c,4.52]$
whenever a cover down to $c\in[E_{11},b]$ is established
with the 11-rule arms below. Here
$$
       E_{11}=\frac{87886987}{19977326}
                  -\frac{\sqrt{10}}{547324}-\frac{\sqrt{165}}{146}.
$$
For all these conclusions a lower bound $T^{2d(u)-\nu}$
in each fixed neighborhood and for each $\nu>0$ can require
$N\asymp T$ (constants can depend on the neighborhood and loss).
In particular $|m-r|\asymp T^{-2}$.
If $u<4.49$ one can require ternary words including in (5).
For $u\ge4.49$ a ternary lower bound with exponent $>1.1$
still holds. Thus **every open interval of length
$10^{-13}$ in $J$** admits this last lower bound.
All bounds on the number of rational values here refer to
pairs. In particular the upper bound does not concern an
arbitrary collection of rational elements of $M$.

## Enough finite pieces

It suffices to exhibit the following property at $u$.
For any neighborhood one can choose $A,B$ including 2 pads
with a single marked piece $B^* 3 A$ and two ordinary pieces
$(\bar B)^* i A$ as in [the companion test](codes.md#when-the-rational-companion-also-works),
with constant 2s outside. The marked maximum is in the
neighborhood and there is fixed positive slack below it
at all the required positions. The terminal pads can be
arbitrarily lengthened.

Indeed, choose $v<u$ with $d(v)>d(u)-\nu/8$ and take the
[equal-length loops](spectrum.md#uniform-lower-estimates-outside-a-small-exceptional-set)
with a ceiling strictly below $u$ and $s>d(u)-\nu/4$.
Choose the pieces close enough to $u$ to retain this slack,
and lengthen the pads so that any concatenation of the
loop tails keeps all the required height inequalities.
At an old site this follows using the unchanged digits
through the 2 pad. At new sites it follows by comparing
with the loop language with all 2s beyond its two end
vertices. For the middle run in (4) choose either parity
after fixing the arms. All loops have even length, hence
the sign in (1) is fixed as requested. Both true numbers
are in the neighborhood for long free words. Apply (12)
and the multiplicity argument for (15) on the entire product
as for (26). This gives the claimed lower bounds. For the
more modest ternary bound one may choose $v<4.49$ with
$d(v)>11/20$ independently of how high $u$ is. The upper
limit follows from (24) on $m$ and continuity of $d$.

## First source of pieces

Use the [seven sources and height tests](../2026-12-28-traces/guards.md#sources-of-the-two-original-arms)
for $u=t_0$. In the five mesh rows
$|u-t|\le 1/(2\cdot10^{13}+1)$. In the high row covering
$[4.312,4.52]$, $u=t$. The first and ordinary seams with
any two retained digits have strict margins when continuing
on the prescribed graph, with the actual long initial arms
kept unchanged. In detail, the original-stem sites in the
first seam, when needed, keep their original bound up to
$2/377^2$ by the 13-digit test. All later sites and all
ordinary seam tests have the stated uniform bounds there.
From each cut state a bounded path leads to a 2 loop.
Take longer and longer prefixes of the chosen arms followed
by those paths and then constant 2s. The resulting maxima
converge to $u$ and all the strict margins persist. This
uses just the single seams in those checks.

## The 11-rule seams

Take any $u>E_{11}$ realized on the two outward paths of the
[11-rule height bound](../2026-12-28-run/eleven.py) with
$A$ starting `1231`, $B$ starting `111111` and subsequent
states 32 and 1 respectively. Only the height test is
needed here. Existence of these paths across a range needs
a separate proof. They exist e.g. throughout $[b,4.312]$
by the [window argument](../2026-12-29-window/README.md).

The marked competitors are bounded by $E_{11}$ using that
height bound. For the other seams replace `111111` by
`21111` in outward order, so read `11112`, one digit
$i\in\{1,2,3\}$, then `1231` across the join. The
[check](distinct.py) builds the 87-state 217-edge simple
graph. For inward reading take its reversal on disjoint
copies of the vertices. At the two root states add paths
reading the entire fixed seam, in the appropriate direction,
to the opposite outward root. Prune dead ends. This tests
each site on a variable arm with any possible past, including
paths crossing that ordinary seam. For a 3 on an edge take
the two largest tails independently. The subset rule retains
all live targets with the greedy alternating digit, minimizing
the first digit. It is exact by digit separation. Repetition
of the subset and parity gives a periodic tail, evaluated by
the same enclosure and quadratic arithmetic as in the marked
calculation. Among 59 candidates for each $i$, the ties for
the largest are precisely edges $46\to53$ and $49\to56$.
Both give $E_{11}$. Fixed seam 3s have an upper bound below
4.3 even using arbitrary tails in $[1/4,4/5]$ at the ends.
At all states there is an exit of length at most four to
state 16, with a 2 loop. Thus the required padded pieces
exist by the same limiting argument. At the endpoint of a
covered interval one may use $u$ approaching it from above
in any given neighborhood for (30), by continuity of $d$.
This explains the weak inequality at $c$.

## A single example below the seam bound

The [last record](verification.json) gives two fixed arms
$A,B$ and middle $J=2^{40}\,21\,2^{40}$. Here $W=AJB^*$.
For this one example the heights are tested directly,
without using the uniform bound $E_{11}$. At all 3s of
each fixed piece other than the true mark, use the actual
prefixes through the two runs of 40 twos and arbitrary
remaining tails in $[0,1]$. All upper bounds are below 4.29.
All the other sites are binary, except the true mark.
This works for periodic repetition and for the independent
codes of (5), allowing all three digits in ordinary pieces.
At a cut within the twos one can use constant 2s outside.
The two central arm prefixes alone put every resulting
marked value in
$$
       (E_{11}-2.1\cdot10^{-36},E_{11}-1.9\cdot10^{-36}),
$$
by integer square-root enclosures. In particular the
primitive period of length 234 gives
$m=\sqrt{N^2-4}/D$ there, and $r=N/D$ is in that same
interval with $0<r-m<10^{-144}$. Both (2) and the reduced
denominator of the square are checked directly.
The bound $(5D)^2<3^{310}$ and the three permitted letters
give $\dim_H K_W>1/310$ in (5). This example uses no
analytic counting result. Neither the pair nor the
difference set proves a full interval here.
