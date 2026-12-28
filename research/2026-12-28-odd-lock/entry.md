# The lower entry and periodic approximation

Keep the notation of the [statement](README.md). Work in the reverse
reading of $W$, in the middle row of the [directed table](directed.md).
The past up to and including digit $-1$ is the repetition of `23133231`,
there is a 1 at the mismatch 0, and we mark $-7$. Let $\mathcal E$
consist of heights $H\le4.12738$ for such words with $h_{-7}=H$.

## A one-sided set in $M$

The minimum $E$ belongs to $\mathcal E$. The local Hausdorff and
packing dimensions of $\mathcal E$ **on the right** at $E$ are
both $d(E)>11/20$. In particular $E\in M'$. The first additional
[closed band](../2026-12-28-bands/bands.txt) contains $E$ in its
interior, so $E\in M''$ as well.

For the upper bound, one of the arms at $-7$ is fixed. In an
$\epsilon$-neighborhood the other belongs to the one-sided projection
of $X_{E+\epsilon}$. Use the equality with upper box dimension and
right continuity of $d$ from the
[dimension argument](../2026-12-28-components/support.md#1-dimension-facts).

For the lower bound replace the mismatch tail $X$ by the repetition
of `113231` exactly $q$ times followed by `1132` and all 2s. For
$q\ge16$ all inserted sites have height less than 4.082 by the
[directed test](directed.md). The new fraction at the mismatch is
strictly larger than $X$, by first difference in place $6q+5$.
The coefficient at $-7$ increases strictly and tends to $E$.
All other old sites stay uniformly below $E$ for large $q$, since
they did so at the minimum and the change on them tends uniformly
to zero. For the uniform strict margin in the original word use the
last eight sites, the preceding copy of the peak and $H_0$.

Choose $q$ making the new maximum $h$ lie in $(E,E+\epsilon)$.
Take an [outer graph](../2026-12-28-components/interpolation.md)
$A(u,k)$ with $E<u$ and $u+e_k<h$. Its principal component has
one-sided dimension at least $d(E)$ by the
[principal heights argument](../2026-12-28-components/support.md#2-principal-heights).
After a sufficiently long run of 2, use any continuation from the
all-2 vertex in that component. Their projections still have dimension
at least $d(E)$ since a fixed finite path from that vertex can be
prepended to the paths from any other vertex. Each such prefix acts
by a bi-Lipschitz fractional linear map. With infinite 2 past all
these continuations have heights at most $u+e_k$. Splicing in the
prescribed word changes those heights uniformly by as little as
desired. All intervening 2s have height below 4. On the prescribed
word the changes are uniformly small too. Hence the maximum stays at
$-7$ and in $(E,E+\epsilon)$, and is again a bi-Lipschitz function
of the free continuation. This proves the lower bound for every
$\epsilon>0$.

## Optimal cost in the word topology

Let $b$ be the oriented minimizing word of height $E$ in the original
reading, so it enters $W$ to the right. Among sequences of periodic
words $b_j$ converging to $b$ on all finite windows the least possible
$\liminf H(b_j)$ is **$R$**. It can be realized as a limit. Indeed
the entrance mismatch persists and the matching portion tends to
infinite length. In a periodic word it must also end, since otherwise
there could be no mismatch. Apply the lower bound for long matches.

Conversely put $X$ on the left of $P_n$ and $Y$ on its right (tails
read outwards). The left mismatch is the one at $b$, not the
extremizer for the two-ended problem. As $n$ grows, any sequence of
sites in these words has a subsequence on which the pointed word
converges to one of the two directed words or one of their periodic
ends, up to phase. These limits have height at most $R$. Looking
at the right end shows convergence of the maxima to $R$. Truncate
each exterior after an increasing number of periods and use the
safe endings followed by long runs of 2. The exterior bounds of
the [directed proof](directed.md) apply for sufficiently large $n$
since both past contexts include 20 matching digits. On the core
the truncation error tends uniformly to zero. Repeat periodically
with runs of 2 tending to infinity, as in the
[proof for finite lengths](finite.md#limsups). This gives the desired
sequence with the left end held in place.

## What another witness would have to do

If $E\in L$, then $E\in S$. Indeed [the band proof](../2026-12-28-bands/local.md#one-free-arm)
puts $E$ in $S$ unless it is isolated in $L$. An isolated value
here is a periodic maximum, either by periodic approximation or by
the simple cycles outside the principal component. A periodic
maximum is quadratic, whereas $E$ has degree four.

Thus $E\in L$ would give periodic maxima approaching it with
arbitrarily long runs of 2. For sufficiently late approximants no
16-digit piece of $W^\mathbb Z$ or its reverse occurs, by the
[finite-past bound](directed.md#a-quantitative-implication-for-a-finite-past)
and periodicity. Taking a centered limit gives a witness of $E$
avoiding every such piece. In particular the witness differs from
$b$ and its reverse. The [quadratic-arm check](algebra.md) restricts
these possible alternate witnesses. Whether even one such witness
exists, and whether $E$ belongs to $L$, remain open here.
