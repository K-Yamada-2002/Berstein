# Periodic maxima of bounded trace

Use the [spectral notation](../2026-12-28-slices/README.md).
Write $I=(4.082,4.52173)$, $J=[4.1,4.52]$, $X_t=\{H\le t\}$
for the sublevel of the supremum of Perron heights, $d(t)$ for
the Hausdorff dimension of its one-sided fractional projection
and $S$ for the support of the variation of $d$.
In this range $S\subseteq L\subseteq M$.

For a real set $E$ and $T\ge1$ let $P(E,T)$ count distinct
maxima in $E$ of periodic words with primitive trace $N\le T$.
Write $P_0(E,T)$ for the same count requiring a realizing word
with a unique maximum in its primitive period and (2) in the
[trace calculation](codes.md). In this count we may require
also $m\in S$ when working in $I$. No condition at any other
representation of $m$ is imposed.

## Uniform lower estimates outside a small exceptional set

For every $\nu>0$ there are $\kappa>0$ and $s_*<1$ such that
outside a subset of $M\cap J$ of Hausdorff dimension $\le s_*$
we have the following. For each remaining $t$, for every
sufficiently large $T$, both signs, and all
$T^{-1-\kappa}\le w\le1/T$,
$$
                  P_0(t\pm[w,2w],T)\ge w T^{2d(t)-\nu}.         \tag{23}
$$
We can require $N\asymp_t T$. For $t<4.49$ we can require
the words to be ternary. One may replace $J$ here by any
compact subinterval of $I$.

Use the [successful block construction](../2026-12-28-slices/marked.md#successful-blocks)
and [stopping proof](../2026-12-28-slices/tree.md), as in the
[product cover for maxima](../2026-12-29-zooms/levels.md#matching-the-orientations).
Recall exactly which choices are used.

1. For a sufficiently small tolerance $\epsilon<\nu/4$, a
   finite cover by threshold neighborhoods $(a,b)$ allows
   $v<a$ with $d(b)-d(v)<\epsilon/8$. Take a finite outer
   graph at $v$ with ceiling $<a$ and its principal component.
   The [uniform background choice](../2026-12-28-slices/marked.md#uniform-finite-background-choices)
   gives one system per neighborhood and alphabet case of
   all-2 based loops of arbitrarily large common even length,
   of total minimum derivative sum $>1$ at $s=d(v)-\epsilon/8$.
   Include the four words $2^h i j 2^{h'}$ of that same length
   with $i,j=1,2$ and both pads longer than the graph memory.
   Indeed all binary windows are legal, and we have a return
   to the all-2 vertex. Use the normalized minimum derivative
   powers giving (3). This preserves the strict exponent
   inequality and only changes fixed constants in the stopping
   proof. The digit 4 below $4.49$ enters only in a possible
   isolated constant-word exception, as in the cited construction.
2. The stopping proof yields countably many products with
   independent such infinite tails after fixed arms and an
   interior winning site, whose heights cover $M\cap J$
   except for a set of dimension strictly below one. The two
   arms contain bridges, long 2 pads, and possibly fixed loops.
   The win is by a positive margin on each whole product.
   For the periodic construction (4), all sites in the two
   free parts, including the fixed loops, still have a strict
   bound below $a$. Indeed extend toward the central part
   by the original pad and then constant 2s, and toward the
   other free part by $J$ of (4) and then constant 2s. These
   comparisons use a path of that component or its reversal.
   Each tail error is bounded by the contraction through its
   pad. Here the middle run in (4) is taken sufficiently long.
   Sites in this run have height below 4. The finitely many
   fixed central heights with the winning site keep their
   inequalities for all sufficiently long free words by
   uniform convergence, using arbitrary infinite loop
   continuations. These arguments also work at outer cuts
   through the middle runs with constant 2s outside. Therefore
   the periodic values belong to $S$ by [the padding test](../2026-12-28-components/refinement.md#results).
3. Apply [the distinct count (15)](counts.md) on each product,
   with loss $\epsilon$, using $2s-\epsilon>2d(t)-\nu$.
   There are only finitely many block systems. The uniformity
   over the fixed arms in that result permits a common $\kappa$
   and a common exceptional dimension bound below one, even
   in this countable union. This proves (23).

## Matching upper estimates and almost every target

For $4\le u\le5$,
$$
                 P((-\infty,u],T)\ll T^{2d(u)} .               \tag{24}
$$
In fact this upper bound counts all words read with a marked
origin and even allows a displayed period that is a multiple
of a primitive one, using the trace of the displayed period.
With four possible digits, the trace of the product is between
the continuant of the period and twice that continuant. Every
word in question passes the per-site minimum tests in
[the uniform pressure bound (1)](../2026-12-28-absolutely/words.md#2-uniform-pressure-for-the-larger-family).
In a dyadic band of inverse squared continuants of size $h$
their number is $O(h^{-d(u)})$. Sum the geometric series from
$h\asymp T^{-2}$ through 1, using $d(u)>11/20$.

Fix a number $A>1$ and $\nu>0$. Outside a set of Hausdorff
dimension strictly below 1 in $J$, for every sufficiently
large $T$ and **all** $T^{-A}\le w\le 1/T$ one has
$$
               P([t-2w,t+2w],T) \le w T^{2d(t)+\nu}.            \tag{25}
$$
Indeed fix finitely many small threshold neighborhoods with
$d(b)-d(a)<\nu/8$ as before. Work on compact parts in them.
For $2^{n-1}\le T\le2^n$ and $2^{-j-1}\le w\le 2^{-j}$ take
the grid of step $2^{-j}$. The count can use all the cells
within three grid steps of the cell containing $t$, and the
upper size $2^n$. A failure requires $\gg 2^{-j+n(2d(a)+\nu)}$
such numbers, each charged to boundedly many cells at that
level. By (24) at $b$ the number of offending cells is
$O(2^{j-3n\nu/4})$, also valid when a single point would
suffice for failure. Summing costs with exponent $s'<1$
such that $A(1-s')<3\nu/4$ gives a convergent series for
$n-O(1)\le j\le An+O(1)$. This proves (25).

Consequently at Lebesgue almost every $t\in J\cap M$,
$$
      P_0(t\pm[T^{-1},2T^{-1}],T)
      =T^{2d(t)-1+o(1)}
      =P(t\pm[T^{-1},2T^{-1}],T) \quad\text{in exponent}.
$$
This is a statement about the two logarithmic growth rates.
At almost every such point the supremum of $\alpha$ allowing
infinitely many **different** periodic maxima with
$0<\pm(m-t)\le N^{-\alpha}$, on either prescribed side,
is strictly larger than 1 and at most $2d(t)$. Use (23)
once with a small fixed loss and (25) with countably many
losses tending to zero and $A=3$. The lower bound works
also with the restrictions in $P_0$. Determining this
approximation exponent exactly remains open here.

## Counts on fixed intervals

If $O\subset I$ is open and $u\in O\cap S$, for all $\nu>0$
and all sufficiently large $T$,
$$
                         P_0(O,T)\ge T^{2d(u)-\nu}.             \tag{26}
$$
To see that there is positive measure of $M$ in $O$ near $u$,
first approximate by a finite word with 2s outside and maximum
in $O$ by the padding test. Use loops as in step 1 below a
slightly smaller threshold, with $s>d(u)-\nu/4$ by continuity
and $s>1/2$. Precede them by sufficiently long 2s in both
directions. The maximum still lies in $O$, and all competitors
are among the fixed finite set of original positions, since
all newly inserted sites are strictly lower. Possible ties
are removed by choosing a subproduct. Indeed varying the
left arm with the right arm fixed, at a later site its
contribution is the earlier left tail with a nonempty word
prepended, strictly contracting on the bounded digit interval.
Thus equality of any two of the finitely many heights excludes
at most one left-arm value. Choose another and restrict both
arms to sufficiently long block prefixes. Now (4) applies as
in step 2. This product has a probability density for its
height by the [smoothing lemma](../2026-12-28-slices/renewal.md).
In particular the image has positive length. We may work
in a smaller relatively compact interval in $O$. Alternatively,
(12) directly gives a total good mass $\gg1$ inside $O$, since
the limiting density has integral one and is supported a
positive distance from the boundary. The word weights and
multiplicities in the proof of (15) give (26) after scaling
the size parameter by a fixed factor.

For every $t\in J$,
$$
  \lim_{T\to\infty}\frac{\log P_0((-\infty,t],T)}{\log T}
  =\lim_{T\to\infty}\frac{\log P((-\infty,t],T)}{\log T}
  =2d(t).                                                       \tag{27}
$$
For the lower bound take $u\in S\cap I$ strictly below $t$
with $d(u)$ arbitrarily close to $d(t)$. Such points exist
by continuity and monotonicity since
[4.1 is approached from below in $S$](../2026-12-29-transpose/guards.md#short-examples-without-a-graph).
One can use the last point of $S$ before $t$ if it exists.
Use (26) on an interval about $u$ below $t$ and then (24).

In the opposite direction, if $F\subset J$ is compact and
disjoint from $S$, then
$$
                       P(F,T)=O_F(T^\lambda),\qquad
                           \lambda<.08 .                      \tag{28}
$$
Use the [nonprincipal component bound](../2026-12-28-split-bounds/README.md#passing-to-heights).
At each point take a neighborhood in which a fixed outer graph
applies with principal maximum below the neighborhood. A
periodic word must lie in a single other recurrent component.
Both its projections have upper box dimension $<.04$. In
a dyadic trace band $[B,2B]$ the displayed period is a prefix
of such a projection with inverse squared continuant
$\asymp B^{-2}$. There are $O(B^{2s})$ such words with $s<.04$
chosen strictly above that projection dimension, by the
upper box bound and bounded local multiplicity at comparable
scales. Sum in $B$ and use a finite subcover.

It follows that Berstein is equivalent to the following
test on **each nonempty open interval** $O\subset J$:
$$
                 \limsup_{T\to\infty}
                  \frac{\log(1+P(O,T))}{\log T}\ \ge\ .08 .     \tag{29}
$$
One can use $P_0$ or a lower limit instead. Indeed the
[earlier dichotomy](../2026-12-28-split-bounds/README.md#theorem)
identifies the conjecture with $J\subset S$. If true, (26)
gives an exponent strictly above $1.1$ on each such interval.
If false, some closed subinterval with nonempty interior
satisfies (28). This reduction still requires a test at
arbitrarily small intervals. No finite sample of intervals
settles (29).
