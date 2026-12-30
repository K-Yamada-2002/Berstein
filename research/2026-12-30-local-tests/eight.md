# The sharp two-arm test at 41/10

Let $q=41/10$. For a doubly infinite sequence of positive digits set
$$
 h_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots],
 \qquad H=\sup_i h_i .
$$
Throughout, the **mark** is at 0. We prescribe $a_0=3$ and the two
outward prefixes $U,V$, allowing the empty word. Use digits $1,2,3$.
Write $[w]$ for the product of the matrices
$[k]=\left(\begin{smallmatrix}0&1\\1&k\end{smallmatrix}\right)$,
$F_w$ for its fractional linear map, $d_w=[w]_{22}$,
$\ell_w=d_w^{-2}$ and $r_w=[w]_{21}/d_w$.
The ratio to be tested is $R=\max(d_U/d_V,d_V/d_U)$.

**Theorem.** Each row of the table gives the least uniform number
$n$ of further digits **on each arm** for the equivalence below.

| restriction | $n$ |
| --- | ---: |
| $R\le2$ | 8 |
| $R\le4$ | 9 |

1. There exists a completion with $H=h_0=q$.
2. There are extensions $U',V'$ by $n$ digits each which admit, inside
   that same pair of cylinders, strict marked maxima on both sides of
   $q$, arbitrarily close to it, with heights in $L_3\cap M_3$.
3. There are such extensions by $n$ with just two marked maxima
   bracketing $q$ (weak inequalities), both $\le q+10^{-5}$.
4. There are extensions by $n$ passing the following finite test.
   Each arm avoids the 39 necessary words of the
   [reviewed equality graph](../../theory/verified/sharp-pressure-410.md)
   and ends at a live one-arm context. The two arm hulls, obtained
   by using the graph's 48-digit rational outer bounds for the remaining
   tails, admit the central equality. For every noncentral 3 in
   $(U')^{\rm rev}3V'$ its lower height using the free end interval
   $J=[2637/10000,3957/5000]$ is at most $q+10^{-5}$.

At one fewer digit, 3 and 4 no longer suffice, even with genuine
strict witnesses in $L_3\cap M_3$ and both tails eventually 2.
Such false tests occur within any prescribed pair of prefixes of
**each** actual equality witness and arbitrarily near the mark height.
Statement 2 by itself implies 1 by compactness for any $n$.
The earlier [eight-digit change bound](../2026-12-28-locks/README.md)
concerns when to make a first alteration on a single arm.

## From exact to finite

For 1 to 2, the projected equality set is perfect by
[its positive dimensional Ahlfors regularity](../2026-12-20-fiber/README.md).
For projected coordinates $x\ne z$ arbitrarily close, pair $x$ with
$11/10-z$, and $z$ with $11/10-x$. Both use the required long
prefixes by disjointness of the digit cylinders. The exact independent
mixing guard gives $h_j<4.099131$ for $j\ne0$ and the resulting
nearby heights belong to both spectra by the same reference.
Statement 2 gives 3. For 3 to 4 all digits must be ternary. Indeed
digits at least 5 are excluded and then a 4 would have height at
least $4+2/5$. The 39 words force a height strictly above
$q+10^{-5}$. Both witnesses thus use allowed tails, there is a zero
on the product of the hulls by continuity, and every lower bound
of the stated kind is necessary.

## From finite to exact

Use the graph rebuilt by [look.py](look.py), which first replays the
[full checker](../../theory/verified/check-full-fiber.py) and compares
its receipt. For clarity, the raw graph chooses the next arm
deterministically at each feasible vertex. The two coordinates are
the unread CF tails. Its matrix, up to sign, is
$$
 [v]^{-1}\begin{pmatrix}-10&11\\0&10\end{pmatrix}[u]
   =\begin{pmatrix}a&b\\ c&d\end{pmatrix}=T
$$
after words $u,v$. The 1,210 raw vertices include 936 with
infinite continuations (called *live* here). The admissible
marked paths are exactly the live paths passing through one of
202 accepted seeds on first reaching 14 or more digits on each arm.

Read the pair in 4 until the chosen arm is exhausted and one
would have to read beyond its end. This entire path exists in
the raw graph. Indeed the 48-digit outer hull of a context
contains the digit image of the corresponding next hull. This
follows by the greedy extremal rule, separation of first digits
and $F_k(J)\subset J$. The central equality on the final outer
rectangle therefore remains feasible throughout. Also, every
lower height at a previously read site, using $J$ at the current
ends, is at most the final lower bound at that site.

First consider a path up to its **last live vertex** $(s,t,T)$
and suppose its live prefix can be continued through an accepted
seed, including when the path has already passed that seed. Call
the read words there $p,q_0$. Exchange arms if necessary, replacing
$T$ by its adjugate, so that the first arm is exhausted at the
stop. Let $x,y$ be the words read since that vertex. In particular
$U'=px$. Either both extra words are empty or the first new edge
leaves the live graph and no later vertex is live. The recursion
`traces` visits every such stop, allowing repeated visits with
different words. There are 641 with the original first arm
exhausted and 664 with the original second arm exhausted. In each,
$|x|\le8$. Thus $p=U B$ with $h=|B|=n-|x|\ge0$.

If $q_0$ does not cover $V$, write $V=q_0 W$ with $|W|\ge1$.
Let $X\in F_x(J)$, $Y\in F_y(J)$ be the unread coordinates of
the equality from 4 at this last live vertex. In particular
$Y=T(X)$. Acting on the vector $(X,1)$ gives
$$
 |cX+d|\,d_{q_0}(1+r_{q_0}Y)=10\,d_p(1+r_pX).
$$
For $k$ the first digit of $y$, or 1 when $y$ is empty, positivity
of the continuants gives
$$
 \frac{d_V}{d_U}\ \ge\
 \frac{10}{|cX+d|}
 (r_U,1)[B]\,(X,1)^t
 \frac{k+r_{q_0}}{1+r_{q_0}Y}.                                      \tag{1}
$$
A nonempty prefix has $1/4\le r_w\le1$. Bound $r_U$ below by
$1/4$ if $|s|>h$, otherwise 0, since the context is a suffix.
Minorize $B$ digit by digit by $1^h$, keeping a last 2 if $h>0$
and $s$ ends in 2. The resulting linear form $b(X)$ is positive.
The maximum of $|cX+d|/b(X)$ on $F_x(J)$ is attained at an endpoint.
The last factor in (1) is bounded below using the upper endpoint
for $Y$ and testing the two endpoints for $r_{q_0}$ (use lower
bound $1/4$ when $t$ is nonempty, otherwise 0).
The two minimum lower bounds in [the receipt](look.json) are
$$
 \frac{3515686346705}{1273718583798}>2,\qquad
 \frac{891889307085}{212286430633}>4 .
$$
This contradicts the relevant ratio restriction. Therefore the live
prefix covers both requested words and gives 1.

### The rejected seeds

It remains possible that the last live prefix has no accepted
continuation. Before reaching the seeds, `early` follows the live
tree and finds exactly two first departures from prefixes of accepted
seeds, the pairs $(12113,2111)$ and its transpose. From each
departure continue in the **raw** graph until some noncentral lower
bound exceeds $q+10^{-5}$. This excludes the path by 4. There are
24 possible stops before this happens, counting the departures.
Use for $p,q_0$ the words just **before** the departure, oriented
by exhaustion as above. A stop with exhausted word $X_0$ of length
less than $n$ is irrelevant. In all other cases
$|X_0|-n\le|p|$. If $q_0$ did not cover $V$ then
$d_V/d_U\ge d_{q_0 1}/d_{X_0[:|X_0|-n]}$. This exceeds 2 in row
one and 4 in row two, checked directly. Thus the prefix just before
the departure also suffices. This includes empty starting words
and ends the proof of equivalence.

## Sharpness inside every actual path neighborhood

Take
$$
 p=211132221111111121,\qquad q_0=121122231123122 .
$$
These reach a live vertex $i$ through an accepted seed. At this
vertex $T(X)=10X/(3X+10)$ and the next step must read the
second arm with digit 1 or 2. The pair
$$
 L=1221321132221111111121,\qquad R_0=1121111111122231123122
$$
is a circuit based there. Alternatively take any prefix of any
accepted path through its seed, continue to $i$ in at most 71
transitions (reverse breadth-first search from $i$ covers all
875 accepted vertices), and append this circuit. Call the words at
that point $p,q_0$ again. Use the following two tests.

| row | $U$ | $V$ | extra digits | extended words |
| --- | --- | --- | ---: | --- |
| 1 | $p3$ | $q_0 3$ | 7 | $pA,q_0 B[:8]$ |
| 2 | $p$ | $q_0 3$ | 8 | $pA,q_0 B$ |

Here $A=33111111$, $B=311213212$ and $B[:8]=31121321$.
Neither root admits a marked equality. Indeed parsing is deterministic
up to $i$ and there the second arm cannot take 3. To check the
ratios take any exact live continuation $X,Y=T(X)$ there. Then
$$
 \frac{d_p}{d_{q_0}}=\frac{1+(3/10+r_{q_0})X}{1+r_p X}.
$$
Bound $r_p,r_{q_0}$ by the reversed final words (the displayed
seed words or $L,R_0$) on $[0,1]$. Multiplying by
$(3+r_p)/(3+r_{q_0})$ or $1/(3+r_{q_0})$ yields a fractional
linear expression in each variable separately. Checking the corners
with $X\in J$ puts the first ratio between $1/2$ and 2 and the
second between $1/4$ and $1/2$.

After $pA,q_0 B$ fill the first arm by $1^{24}2^\infty$ or
$2^\infty$, and the second by $2^\infty$. The two signs of
$T(X)-Y$ are strictly opposite, already with 16 final twos and
free $J$ ends. The monotonicity of $F_{q_0}$ gives opposite signs
for $h_0-q$, irrespective of parity. The common prefixes give
$|h_0-q|<2\cdot10^{-6}$ and this tends to zero along longer
prefixes. At the last nine old sites on either arm and all new
sites, the 3's have height below $4.09999$ by the free-end test
in `sharp`. At earlier noncentral sites each of the two
fractional terms changes by at most
$\operatorname{diam}F_{1^9}(J)$ from an actual continuation, by
positivity of continuants. Twice this plus $4.099131$ is still
less than $4.09999$. This proves strictness. Such eventually
constant arms give heights in both spectra, for example by
periodic repetition with growing runs of twos between copies
and closedness.

In fact at each small scale $r$ there are
$\asymp r^{-\delta}$ distinct false root pairs of each type
with both $\ell_U,\ell_V$ in $[c r,r]$ for a fixed $c>0$, where
$\delta=\dim_H D$ for the exact first arm set $D$.
Stop each exact path when both scales are at most $r$. They are
still comparable to $r$. The denominators increase by a factor
at most 4 per step, and the bounded graph matrices and their
adjugates bound both denominator ratios at every live vertex by
the same vector identity as in (1). The 71 transitions, the circuit
and the extra root digit cost bounded factors. A separated
packing of the Ahlfors regular equality set now gives the lower
bound, since the construction stays within $r$ of its starting
point in both coordinates. For the matching upper bound even
among all false tests in 3 at these scales, each bracketing pair
has heights within $2r$ of $q$. The [linear proximity theorem](../2026-12-20-fiber/README.md)
places it within $O(r)$ of the equality graph. This graph has a
cover by $O(r^{-\delta})$ balls of radius $r$. Each ball meets a
bounded number of candidate pairs, by disjoint cylinders of
incomparable words and bounded nesting for scales in $[cr,r]$
(two further digits at least double the denominator).
