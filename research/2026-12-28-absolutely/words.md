# Word estimates including a movable exterior

Use one integer $A\ge4$, the alphabet $\{1,\ldots,A\}$ and $4\le A\le t\le A+1$.
Every bi-infinite sequence of Perron heights bounded by $t$ uses only
these digits. A digit $A+1$ would already exceed the upper endpoint,
including at equality of the parameter with that endpoint. All
constants in this file may depend on $A$. All words are read in the
direction of composition, with
$$
 F_i(x)=1/(i+x),\quad x_v=F_v(0),\quad r_v=x_{v^{\rm rev}},\quad
 \ell_v=Q_v^{-2}
$$
for the continuant $Q_v$. For the empty word use the identity map.
The matrix with rows $(0,1),(1,i)$ gives
$$
 |F_v'(x)|=\ell_v(1+r_v x)^{-2},\qquad
 \ell_{vw}=\ell_v\ell_w(1+r_v x_w)^{-2}.
$$
In particular the scales are unchanged by reversal,
$C_A^{-|v|}\le\ell_v\le2^{1-|v|}$ with $C_A=(A+1)^2$,
and appending one letter costs at most a factor $C_A$.

Let $X_t$ be the shift of sequences with all heights $\le t$ and
$s=s(t)=d(t)$ the Hausdorff dimension of its projected fractional tails.
Use $\mathcal W_m(t)$ for its words and $\mathcal V_m(t)$ for words
$v$ satisfying
$$
 h_i^-(v)\le t\quad(1\le i\le m).
$$
Here $h_i^-$ is the **minimum at that site** over arbitrary bilateral
extensions on the alphabet, without constraints at any other site.
In each direction use one of the two extremal infinite tails
(depending on the parity of the number of digits out to the end).
The choices at different sites need not agree. Thus $\mathcal V$
has a particularly simple one-site test. It is factorial (closed
under subwords), invariant under reversal and contains $\mathcal W$.
Write $w_t(v)=\ell_v^s$ and use the empty word of weight 1.

## 1. Branches on opposite sides of 2

We give the details of adapting the
[uniform grid argument](../../theory/verified/grid-pressure.md).
Pressure means the exponential rate of the sum of weights over
length-$m$ words, in logarithmic units per digit. At exponent $s$ the
pressure for $\mathcal W$ is zero and every length sum is at least 1.
This follows by submultiplicativity and the
[cover and parsing argument](../2026-12-28-components/support.md#1-dimension-facts)
on any finite alphabet. Changing the exponent by $c>0$ decreases
pressure by between $c\log 2$ and $c\log C_A$.

Write $D=11/20$. We have $s>D$ and **strictly negative** pressure at
$s$ for the full alphabet $1,\ldots,A-2$, with the gap uniform in $t$.
For $A=4$ use the [integer binary pressure check](../../theory/verified/grid-pressure.md#1-elementary-pressure-and-exact-binary-threshold).
The ternary family avoiding 13 and 31 is in $X_4$ and has positive
pressure at $D$, whereas the binary family has negative pressure
there. For $A>4$, the smaller alphabet includes that ternary family.
Its full shift is contained in $X_A$. At its own dimension, allowing
in addition the length-three block $2\,(A-1)\,2$ at arbitrary disjoint
aligned positions gives positive pressure. Indeed concatenate arbitrary
triples from the small alphabet or this one extra triple. Every height
is $<A$, including at $A-1$ since both its neighbors are 2. In a sum
over $k$ triples, permitting the extra choice at one more slot multiplies
the sum by at least $1+c_A$. Conditional on any preceding and following
digits this follows by the product estimate for $\ell$, and the fixed
positive weight of the new triple. The triple slots parse uniquely.
Iterate starting from a sum at least 1. This gives a strict gap already
at $t=A$.

In a prefix tree with no simultaneous children 1 and $j\ge3$, all
children at each node lie either in $\{1,2\}$ or in $\{2,\ldots,A\}$.
At every depth $m$ its total weight is at most $C e^{-\lambda m}$,
for fixed $\lambda>0$. Here is a comparison that also works for
the four-digit case. Starting at the right, replace the sets of
children by the full set $\{1,\ldots,A-2\}$, keeping the last two
positions unrestricted on the original alphabet and ultimately
also keeping the first two unrestricted. At each replacement the
allowed suffix set has already been enlarged to a common set for
every child. With prefix $u$ and fixed suffix $v$,
$$
 Q_{uiv}=Q_u Q_v(i+r_u+x_v).
$$
For $x=r_u+x_v$, replacing $\{2,\ldots,A\}$ does not reduce total
weight provided
$$
 \left(\frac{1+x}{A-1+x}\right)^{2s}
 +\left(\frac{1+x}{A+x}\right)^{2s}\le1 .
$$
For $A\ge5$ the two terms are at most $(1/2)^{11/10}<47/100$
and $(3/7)^{11/10}<40/100$, since $x\le2$. For $A=4$ both tails
have at least two digits, giving $x\le 2(5/6)=5/3$. The bounds
are $(4/7)^{11/10}<55/100$ and $(8/17)^{11/10}<44/100$. All four
comparisons follow by raising to the tenth power. The $\{1,2\}$
case is inclusion. Thus the pressure gap for the small alphabet
bounds the original sum, absorbing the four unrestricted letters.

## 2. Uniform pressure for the larger family

We need the following two bounds, uniformly on $[A,A+1]$.
$$
 \sum_{v\in\mathcal V_m(t)}w_t(v)\le C,\qquad
 \sum_{v\in\mathcal V(t),\,h/2<\ell_v\le h}w_t(v)\le C
 \quad(0<h\le1).                                             \tag{1}
$$
We detail the reduction to the splice argument of the grid proof,
in particular the weaker extension test and the constants.

* The pressure of $\mathcal V$ equals that of $\mathcal W$. For
  each fixed length $l$, every factor of length $l$ sufficiently
  far from both ends of a word in $\mathcal V$ is in $\mathcal W_l$.
  Otherwise a subsequential bilateral limit, centered on an offending
  factor, belongs to $X_t$. In fact each fixed site's values over
  all completions converge to one number, since its two distances
  from the ends tend to infinity. Blocking into pieces of length $l$
  and bounded remainders now gives the equality by taking the
  infimum over $l$. Thus the length sums at $s$ are
  $O_{t,\epsilon}(e^{\epsilon m})$ for every $\epsilon>0$.
* For a set of pairs of length-$m$ words in $\mathcal V$, require
  a rectangle of prefixes $P,Q$, meaning all four choices between
  1 and some $j\ge3$ after $P$, and between 1 and some $k\ge3$
  after $Q$, occur in pairs. If there is no rectangle, paired
  product weight is at most $C_t e^{-\lambda' m}$ with
  $\lambda'>0$. Indeed choose $l=\lfloor\theta m\rfloor$ with
  $0<\theta<\lambda/(4\log A)$. For each two left prefixes of
  length $l$ first differing by 1 versus a digit at least 3,
  the right words compatible with both have no such split.
  Delete these right words, losing at most
  $C A^{2l}e^{-\lambda m}O_{t,\epsilon}(e^{\epsilon m})$.
  For each surviving right word the tree of left prefixes up
  to length $l$ has no such split, costing in total at most
  $C e^{-\lambda l}O_{t,\epsilon}(e^{2\epsilon m})$.
  Choose $\epsilon$ small.
* For a middle word $V$ with $m$ letters removed at either end,
  use the outward pairs $x,y$ with $x^{\rm rev}Vy\in\mathcal V$.
  If a rectangle exists, $B_V=2P^{\rm rev}VQ2$ has every height
  strictly below $t$ throughout the block, for all exteriors.
  Indeed for each internal site use the quadrant which increases
  both terms of its height, and take a minimizing completion at
  **just that site** of the corresponding original word. Tails
  beginning with 2 are strictly between those beginning with 1
  and with a digit at least 3. The two new centers have height
  $<4$. Hence the selected blocks concatenate freely.
  Grouping by the two prefix lengths gives distinct words of
  common length in each group. Their total weight is at most
  $4^s$, since larger weight would give positive pressure under
  arbitrary concatenation. Costs of changing the two ends and
  multiplicities are bounded in terms of $m,A$. The remaining
  middle words cost at most $C_t e^{-\lambda' m}$ times their
  length sum. Fixing $m$ large proves the length bound by
  induction, first at each $t$.
* The constants can be made uniform. Indeed the same selection
  using actual $\mathcal W$ words gives freely concatenable
  groups with a weight sum bounded below independently of length,
  by taking $m$ even larger so bad weight is $<1/2$. At any
  exponent $s-\delta>0$ a sufficiently long such group has weight
  $>4^{s-\delta}$ and a strictly positive safety margin by compactness.
  This gives left continuity of $d$ inside the parameter interval.
  The upper bound from one finite length with negative pressure at
  $s+\delta$ gives right continuity by nested compactness of the
  shifts. For fixed length the sets $\mathcal V_m$ are locally
  contained in the set at the given parameter, by the minimum test.
  As in [Section 4 of the grid proof](../../theory/verified/grid-pressure.md#4-continuity-and-uniformity),
  take a finite subcover of neighborhoods each having a fixed
  block length with log weight per digit $<\epsilon$ at the varying
  exponent. This makes the initial subexponential estimates uniform,
  and therefore also the rectangle and length estimates.
* For arbitrary scales, do the same with $\ell\in(h/2,h]$.
  Dropping $m$ letters at either end gives
  $2^{2m-3}h<\ell_V\le 16 C_A^{2m}h$ by the two product bounds.
  In the good case $\ell_{B_V}\asymp_{A,m}h$. Group also by
  length modulo a sufficiently large fixed integer so each
  group is prefix-free, using $\ell_w\le2^{1-|w|}$. Still the
  weight is at most $4^s$ by unique parsing and the length bound
  (only linearly many lengths after $k$ concatenations).
  For the bad case at most $O_A(m)$ strictly larger dyadic
  bins of $\ell_V$ occur for $m\ge2$. Take $m$ so large that
  $C e^{-\lambda' m}$ times this number is $<1/2$.
  Induct on the dyadic bins, absorbing short words and then
  taking a union of at most two bins. This proves (1).

## 3. Concentration and an interface test

Let $\mu_{t,m}=\sum_{v\in\mathcal V_m(t)}w_t(v)\delta_{x_v}$.
For every interval $U$ of length $h\ge2^{1-m}$,
$$
                  \mu_{t,m}(U)\le C h^s.                    \tag{2}
$$
This still holds with an arbitrary terminal argument in $[0,1]$
even if chosen separately for each word, and for reversed words.
Stop at the first prefix of scale $\le h$ for $h<1$. The
intervals $F_p([0,1])$ have disjoint interiors and lengths at
least $h/(4C_A)$. Boundedly many meet $U$, and each has total
weight at most $C h^s$ by (1) for the remaining length.
In particular, to estimate the weight with a specified $h_i^-$
in $U$, it suffices that **one** direction contain $j$ digits
with $2^{1-j}\le h$. Fix all letters outside those $j$ adjacent
digits, sum using (2), and then sum the fixed fragments using
(1). Factoriality and submultiplicativity permit this upper
bound. The same proof works with an adjacent segment inside
one of several independently weighted words, starting immediately
next to the tested center. Fixed constant factors in the lower
bound on $h$ can be absorbed by enlarging the test interval.

Let $v,z$ have lengths $\ge b$. Among independent
$v\in\mathcal V_m(t), z\in\mathcal V_l(t)$ the exact test
$vz\in\mathcal V_{m+l}(t)$ implies the cheaper one that the
last $b$ letters of $v$ followed by the first $b$ letters of
$z$ pass the minimum test. The total product weight passing
the cheap test and failing the exact one is
$$
                       O(b\,2^{-Db/2}).                     \tag{3}
$$
For a failing site with $j\ge b/2$ intervening digits up to
the join in its own word, its standalone minimum lies within
$2^{1-j}$ of $t$. Apply (2) in that direction and sum over
$j$. For $j<b/2$ the minimum in the short word of length $2b$
lies within $C2^{-b/2}$ of $t$ since both ends are at least
$b/2-O(1)$ letters away. Use (2) on the side **away** from
the join in the same short half, and sum over these sites.
Here and below distances in letters count complete intervening
digits. Changes of an absolute constant due to integer parts
do not affect the bounds.

## 4. Cost of increasing the parameter

Let $\nu$ denote the Stieltjes measure of $d$. If $A\le a<u\le A+1$,
$w=u-a$ is small, and $M$ is a positive integer with
$2^{2-M}\le w$ and $M\le 100\log_2(1/w)$, put
$$
 P=\sum_{i=3}^A(\mu_{u,M}*\mu_{u,M})([u-i-2w,u-i+2w]).
$$
Then
$$
                   \nu((a,u])\le C P\le C' w^{s(u)}.        \tag{4}
$$
The second inequality follows from (2) on just one arm.
For any $k>2M$ take an actual extension of each word of
$\mathcal W_k(u)$. If some site at least $M$ digits from
the ends has height $>a$, its digit is $\ge3$ and the two
outward arms cut at exactly $M$ digits contribute to $P$.
This uses the error at most $2^{2-M}$ when their terminal
arguments are replaced by zero. Sum the other two pieces
by (1) at exponent $s(u)$. Otherwise the inner word of
length $k-2M$ belongs to $\mathcal V_{k-2M}(a)$. Bound its
weight using (1) at $s(a)$ and the maximum possible scale,
and sum the two outer pieces at $s(u)$. Thus
$$
  1\le C_1 kP+C_2 2^{(1-k+2M)(s(u)-s(a))}.
$$
For $P=0$ send $k$ to infinity. Otherwise
$k=\lfloor(2C_1P)^{-1}\rfloor$ is much larger than $M$
for small $w$ by the second inequality. The first term
is at most $1/2$, proving (4). This proof does not require
that the two independently chosen arms can be spliced.
It uses only the implication from an actual high site.


## 5. Other end conditions, including safe words

At each end of a word one can independently choose the minimum
($-$) or maximum ($+$) contribution over exterior tails, testing
the resulting height at each site against $\le t$. Denote the
four families by $\mathcal V_m^{ab}(t)$, $a,b\in\{-,+\}$.
The signs refer to ends in reading order, regardless of parity.
The family $--$ is $\mathcal V$, while $++$ requires the height
bound for **all** exteriors at every site. Use $\mu_{t,m}^{ab}$
for the corresponding sums of point masses. These sets are
contained in $\mathcal V$, so (1),(2) remain upper bounds. The
one-site interval estimate still works with either extremum,
since the terminal argument is fixed by the sign and parity.

The $++$ family need not be factorial. The required rule is
$$
        vz\in\mathcal V^{ab}(t)
      \Longrightarrow v\in\mathcal V^{a-}(t),\quad
                      z\in\mathcal V^{-b}(t).               \tag{10}
$$
The outer contributions are preserved and on the new edge
we take the minimum. A short word around the join still passes
$--$. Conversely the mass in these two families passing that
short $--$ test but failing the $ab$ test is bounded by (3).
At sites far from the join only the single new end's contribution
can change, by at most $2^{1-j}$. At sites near the join both ends
of the short word are remote. This proves the same estimate, and
the same three cases in the moving-cap proof, for all four
choices, with the standalone tests in cases 1 and 2 carrying
their inherited signs.

There is also a uniform **lower** bound on total mass of
$\mu_{t,m}^{++}$ for all sufficiently large $m$. In Section 2
the selection from actual words of a given large length $k$,
deleting $a_0$ letters at each end, produces strictly safe
words of lengths between $k-2a_0$ and $k+2$ with a total
weight bounded below uniformly. Take $k=m-2$, select one
length retaining a fixed fraction and pad on the right by 2s
to length $m$. This is injective, with bounded weight loss,
and preserves safety since 2 has height $<4$. Products of
$++$ words are themselves $++$.

The strict margins in the splice proof were used for left
continuity and this fixed-length supply. In (10) and all
subsequent estimates non-strict tests suffice.
