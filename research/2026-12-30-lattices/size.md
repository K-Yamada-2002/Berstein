# The cost of a finite description

For the entire sublevel $X_t$ use the
[finite-description problem](../2026-12-28-rational-dimension/graphs.md).
Minimize the number $b_t(h)$ of forbidden words, the longest length
$m_t(h)$, and the number $v_t(h)$ of vertices in a presenting
graph separately over approximations
$$
              X_{t-h}\subseteq Y\subseteq X_{t+h}.
$$
A presentation reads one digit per edge, with nondeterminism
allowed. In any statement one may tighten either inclusion to use
$t$ in place of $t-h$ or $t+h$. The other tolerance is unchanged.
Work on any fixed finite alphabet containing all the needed
digits. Extra forbidden single digits cost only a constant.

At **every** $t\in J=[4.1,4.52]$ including irrational parameters,
there is a uniform saving $\eta>0$ with
$$
 b_t(h)\ll h^{-d(t)+\eta},\qquad
 v_t(h)\ll h^{-d(t)+\eta}\log(1/h).                             \tag{26}
$$
The same holds on compact subintervals of $(A,A+1)$ for $A\ge4$,
with constants for that subinterval. In contrast at every integer
$k\ge4$, with $\varphi=(1+\sqrt5)/2$,
$$
 \begin{aligned}
 b_k(h)&\asymp_k h^{-d(k)},\\
 h^{-d(k)}&\ll_k v_k(h)\ll_k h^{-d(k)}\log(1/h),\\
 m_k(h)&=\frac{\log(1/h)}{\log\varphi}+O_k(1).
 \end{aligned}                                                   \tag{27}
$$
In particular (26) also improves the upper bound on the
[sharp exponential order at rationals](../2026-12-28-rational-dimension/graphs.md).
We leave the factor $\log(1/h)$ between the bounds for $v_k$
open. The statements concern the full sublevel. A construction
producing some selected maxima can use much smaller graphs.

## Upper bounds

Use the [successive halvings](../2026-12-28-rational-dimension/graphs.md#upper-bounds)
ending at $r=h$, with the inner threshold $t$ or $t-h$.
At scale $r$ after the initial step, every prohibited word has
a witness with all heights $\le t+2r$ and central height above
$t-h$, hence its pair lies in $D_t(2r)$. Each arm is stopped
at first scale $\ell\le r/8$. Boundedly many such cylinders
meet one radius-$2r$ ball. Apply
[(16)](cover.md#marked-heights) and sum geometrically, decreasing
$\eta$ to keep $d(t)-\eta$ bounded away from zero. For $t=k$
use just the one-arm upper bound $O_k(r^{-d(k+2r)})=O_k(r^{-d(k)})$
and the sum condition on the two arms. These estimates suffice
at small scales, and earlier steps cost a constant.
The longest suffix construction for the graph costs at most
one plus the sum of the forbidden lengths in vertices.
The first-stop lengths are at most
$\log(1/r)/(2\log\varphi)+O(1)$ on each side by the lower
bound $Q_U\ge {\rm Fib}_{|U|+1}$, attained on strings of 1s.
This proves the upper bounds simultaneously.

## Lower bounds at an integer

Use the safe family (19) at ceiling $k-h$ and scale $Lh$ for
a sufficiently large **constant** $L$. By
[(18) and (19)](variation.md) there are $\gg_k h^{-d(k)}$
prefix-free words $B$ with
$$
                       c_k Lh\le\ell_B\le Lh .
$$
Use the alphabet at $k-h$ from that construction. Put the digit
$k-1$ at a center, and use arms beginning with $2$ and $11$.
If the ensuing fractions are $x$ and $y$ respectively, then
$$
              h_0-k=\frac{y-x}{(2+x)(2+y)} .
$$
After each chosen $B$ we may put the four two-digit binary words,
then infinite 2s. For fixed $B$ order these four fractions
$x_0<x_1<x_2<x_3$. Separation is $\gg_k Lh$ even allowing
arbitrary exteriors on our alphabet beyond the two binary digits,
and the order is unchanged. This follows from the positive
first-digit separation on the invariant hull and the minimum
derivative bound $\ell_B/4$. Choices from **different** $B$
are ordered and separated by the same lower bound up to a
constant, by first disagreement before either word ends.
All noncentral sites in the proposed sequences have heights
$\le k-h$, even when the two arms use different $B$, by safety
and the bound for binary digits. Fix $L$ large enough that any
of the indicated strict orders gives $|h_0-k|>h$.

For each $B$ take the excluded pair $(x_1,x_2)$ and the two
required pairs $(x_3,x_2)$ and $(x_1,x_0)$. Any prohibition
witnessing the exclusion must contain **both** copies of $B$
and extend into the two extra digits on both sides. Otherwise
one of the required pairs contains it too. In the ordered list
the first two fractions use one first binary digit after $B$
and the last two use the other, irrespective of orientation.
Thus $x_1,x_2$ already have **different** first digits there,
and this information forces a height above $k+h$ for every
exterior in our alphabet. If the very same prohibition occurs
in another excluded word, that site must consequently be
its unique high center. At this alignment the prefix-free
$B$ is unique. Thus at least one different prohibition is
needed for each $B$.

For the vertex bound take one required pair $(x_3,x_0)$ per
$B$ with $x$ on the left, and choose a vertex just after the
center on a presenting path. If two coincide, join the smaller
left choice to the larger right choice across the two words.
This is excluded by the separation across different $B$.
Hence all these vertices are distinct.

For the length bound use just $B=1^n$ with $n$ the largest
integer with $\ell_B\ge Lh$. The same four choices and two
required comparisons apply. The argument forcing the
prohibition to include both copies uses no comparison across
words, so $m_k(h)\ge 2n+1$. Since
$\ell_{1^n}={\rm Fib}_{n+1}^{-2}$, this proves (27).
