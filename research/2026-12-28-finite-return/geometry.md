# Quantitative geometry for the finite return estimate

All logarithms are to base two. Use the [input conventions](coding.md).
Let $F_a(z)=1/(a+z)$, $F_w$ its composition in word order,
$Q(w)$ the lower right entry of its standard nonnegative matrix.
Write $w^*$ for reversal. By matrix multiplication,
$$
  Q(u)Q(v)\le Q(uv)\le2Q(u)Q(v),\qquad Q(w^*)=Q(w).
$$
The lower left entry of $F_w$ divided by $Q(w)$ is $F_{w^*}(0)$.
The absolute derivative on $[0,1]$ lies between $1/(4Q(w)^2)$
and $1/Q(w)^2$.

In both graphs, with $U_i,V_i$ the words up to cut $i$, use
$$
       S_i=\log(Q(U_i)Q(V_i)).
$$
For every fragment between two cuts $i\le j$, assume the ratio
of its two continuants is in $[2^{-h},2^h]$. Each digit increases
$S$ by at most $\log(A+1)$, and two digits on one arm by at
least one. Also $S_j-S_i$ differs from the log of the product
for the fragment by at most two. This proves both estimates in
(1) of the [finite return estimate](coding.md). It also bounds the
diameter of either projected cylinder at a cut by $2^{3h-S_i}$.

Take $A\ge2$ and $2A\le2^h$. Fractional tails lie in
$J=[1/(A+1),(A+1)/(A+2)]$. The gaps between $F_a(J)$ are at
least $(A+2)^{-3}$ by subtraction. At a first divergence the
graph reads the same arm on both paths. The derivative through
the common word of that arm since cut $j$ is at least
$2^{-2-3h-hm}$ when the divergence is in the next $m$ edges.
Thus the separation required for [Section 1](coding.md#1-few-choices-after-a-bad-cut)
holds. We will check comparability between arms on each graph.

## Monotonicity

At a sampled edge $i$ write $X$ for the fractional remainder
immediately after that digit on its arm. In the simultaneous
problem both pasts at the start are fixed, so the height at this
site has derivative one in $X$ once the prefix is fixed.
At a marked rational level $q$ with central digit $a_0$ and
prefix $w=vd$ through this digit $d$ it is
$$
        d+X+F_{v^*a_0}(q-a_0-F_w(X)).
$$
Between any two admissible values of $X$ the innermost opposite
arm stays in $J$ by monotonicity. Both derivative factors in
the product have nonempty words. The derivative of the height
lies in $[1-(1+\min J)^{-4},2]$, in particular it exceeds
$2^{-2h}$. This is the [marked monotonicity calculation](../2026-12-28-rational-dimension/coordinates.md).
In either case the arm fragment from $i$ to $j$ contributes a
factor with constant sign and absolute value at least
$2^{-2-3h-(S_j-S_i)}$. This proves the second condition.

## Join error

Suppose the reference reproduction includes $(l-k,r+k]$, and
consider a digit at $l<i\le r$. For the inward fraction, the
word in reverse between cuts $l-k$ and $i-1$ on that arm is
unchanged. Its derivative is bounded by
$$
  2^{3h-(S_{i-1}-S_{l-k})}
    \le 2^{4h+1-k/2-(S_i-S_l)} .
$$
For the outward fraction use the fragment from $i$ to $r+k$,
obtaining $2^{3h+1-k/2-(S_r-S_i)}$. The free tails take values
in $[0,1]$. These estimates give (2).

For an entrance through $l$ in the marked problem that is
reproduced through $l+k$, at an earlier digit the outward
fraction varies by at most $2^{3h+1-k/2-(S_l-S_i)}$. Its inward
fraction uses unchanged inward digits, the center, and the
entire opposite arm. The change in this last arm is at most
$2^{3h+1-k/2-S_l}$. The preceding maps do not increase it.
This proves the entrance estimate, uniformly even for long
entrances.

## Loop scores

At every vertex in use one arm determines the other through
a nonsingular linear fractional relation. For a list of loops
in the [construction](coding.md#3-selecting-loops-and-checking-all-joins),
append the same infinite continuation after each loop (repeat
any one of them). If two first-arm words coincide, those two
infinite first arms coincide. The other infinite arms then agree.
Their loop lengths on that arm are equal, so those words agree
as well. Graph determinism now gives identical labeled loops.
The same reasoning works from the other arm.

A list with $b$ loops has a projection of Hausdorff dimension
at least $\log b/\log(4Q_{\max}^2)$ on its first arm. For $b>1$
the equal-length distinct words send $J$ into compact sets
separated by a gap $g>0$. Every composition of $n$ such maps
has derivative at least $(4Q_{\max}^2)^{-n}$. A ball of diameter
less than $g(4Q_{\max}^2)^{1-n}$ meets at most one cylinder of
$n$ loops. Assigning each cylinder mass $b^{-n}$ and summing over
any small cover proves the bound. A fixed finite entrance does
not change the dimension. For each fixed vertex the other
projection has the same dimension by the linear fractional
relation away from its pole.
