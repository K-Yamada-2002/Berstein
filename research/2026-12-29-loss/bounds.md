# The two easy directions

Use the notation of the [digit count](clock.md). For a subshift $Y$
write $Z_m(Y,t)$ for the sum of $\ell_w^t$ over its length-$m$
words. Put $P_Y(t)=\lim_m m^{-1}\log Z_m(Y,t)$, the infimum by
submultiplicativity. Its zero is the one-sided dimension $d(Y)$,
as in the [word criterion](../2026-12-28-components/support.md).
For $b\ge a\ge0$ the scale inequalities give
$$
 (b-a)\log 2\le P_Y(a)-P_Y(b)\le (b-a)\log16.                 \tag{2}
$$
For $X=X_q$ we use two uniform estimates from the
[grid theorem, Sections 1–4](../../theory/verified/grid-pressure.md).

* The sum at exponent $s=d(X)$ over all words of any one length
  that admit some bilateral ternary extension with heights at most
  $q$ **at their own positions** is at most $C$.
* For each sufficiently large $N$ there is a length $M=N+O(1)$
  with a family $\mathcal A$ of words of that length of total
  weight at least $c>0$ at $s$. Every position of every word
  has height strictly below $q$ under **all** ternary exteriors.
  Indeed use the good splice and pigeonhole its bounded set of
  length changes. We call these words protected.

All $O(1)$ bounds for lengths are independent of $n,N$. Put
$h=\rho^n$.

## Inner approximation

Forbid every balanced window of total length $n$ including its
marked 3 whose upper bound with exterior arguments in $J$ is at
least $q$. That is, enumerate all splits and keep only those
where the successive sides are the ones prescribed by the reading
rule on the given digits. Also forbid their reversals.
The resulting shift $I_n$ lies strictly below $q$ with a uniform
margin for each $n$, by finiteness. Sites 1 and 2 are harmless.
This is a reversal-invariant rule of length $n$.

Take $N=\lfloor b/h\rfloor$ with $b>0$ small and use the family
$\mathcal A$ above. Each factor of any word in it occurs in $X$
by padding with all 2s. The total weight of words containing any
of the forbidden windows is at most $C' M h$. Indeed at any one
starting position the prefix and suffix each cost at most $C$,
and the middle costs $O(h)$ by (1) for $\mathcal W_n$, with the
reflection included. The total can be made less than $c/4$.

We must prevent forbidden windows crossing new joins. In *any*
concatenation of the original protected words each such occurrence
belongs to $X$ in the sense that the entire bilateral concatenation
does. Its center lies in the first or last $n$ positions of one
word. At least one complete arm of the window lies in that same
word because $M>2n$. By the end of [the comparison](clock.md)
its first $k=\lfloor c_1 n\rfloor$ digits form a prefix of a
projection of $\Gamma$. Remove every word admitting such a prefix
in either direction at any of these possible centers, counting
only prefixes contained in the word.

For the projected prefixes of length $k$ one has
$\sum_w\ell_w^\delta=O(1)$. Each cylinder contains a point of
the projection, and a ball about this point of radius $c_2\ell_w$
meets the projection only in that cylinder by the separation
bound at the first differing digit. Use the Ahlfors lower bound
and sum the masses. Thus at exponent $s$ the cost of removing
words at the ends is
$O(n\,2^{-k(s-\delta)})=o(1)$, with the two other word pieces
again bounded by the uniform estimate. This leaves weight at
least $c/2$. No arbitrary join of the remaining words can contain
a forbidden window. In particular all finite concatenations occur
in $I_n$.

The product estimate and unique parsing at fixed length $M$ give
$P_{I_n}(s)\ge M^{-1}\log(4^{-s}c/2)$. By (2),
$$
                         s-d(I_n)\ll h.                       \tag{3}
$$
No growing block of padding is paid for at each join.

## Outer approximation

Let $O_n$ be the shift allowing exactly the length-$n$ blocks
of $X$. For a site of height $>q$ in $O_n$, read a balanced
window there. This same entire marked string occurs in $X$, so
its pair belongs to $\mathcal W_n$. Put $Z_N=Z_N(O_n,s)$.

If $N<2n$, split into at most two pieces of length at most $n$,
both in the language of $X$. Otherwise choose a bilateral extension
in $O_n$ of each $N$-word. Set aside the first and last $n$
positions. If there is no high site in the middle, the uniform
estimate bounds the weight of all three pieces separately.
If there is one, take the **first** high site in the middle.
Its window lies inside the $N$-word. The part preceding the
window has weight sum at most $C^2$ for any fixed length, using
the first $n$ positions or a part thereof, and then only sites
with height at most $q$. The unexamined suffix of length $i$ costs
at most $Z_i$. Summing over window strings with marks and over
suffix lengths gives
$$
          Z_N\le C_3+C_4 h\sum_{0\le i<N}Z_i .
$$
For a given suffix length the entire window has length $n$ and
its mark is already counted, so no extra factor $n$ is needed.
Induction gives $Z_N\le C_3(1+C_4h)^N$ with $C_3\ge1$.
Consequently
$$
                         d(O_n)-s\ll h                         \tag{4}
$$
by (2), without assuming uniform pressure bounds on the varying
shifts $O_n$.
