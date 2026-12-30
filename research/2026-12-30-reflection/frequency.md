# A parity criterion for the support of dimension variation

Let $J=[4.1,4.52]$ and let $S$ be the support of variation of
the Hausdorff dimension of the one-sided fraction set of
$X_t=\{H\le t\}$. Use $\epsilon=10^{-4}$. For an irrational
$\alpha=[0;d_1,d_2,\ldots]$ put
$$
 h_n(\alpha)=d_n+[0;d_{n-1},\ldots,d_1]+[0;d_{n+1},\ldots],
 \qquad \lambda(\alpha)=\limsup_n h_n(\alpha).
$$
These are the Perron heights with finite past and the Lagrange
constant. For bilateral words take the infinite past as usual.

**Criterion.** For $t\in J$ the following are equivalent.

1. $t\in S$.
2. There is an irrational of Lagrange constant $t$ with the digit
   2 of natural density one.
3. There is an irrational of Lagrange constant $t$ with arbitrarily
   long intervals of indices on which at least one parity has
   $h_n(\alpha)\le t-\epsilon$ throughout.

The failure of 1 has the following uniform consequence.
For any compact subset $K\subset J\setminus S$ there are $N$
and $\eta>0$ with both properties below for every $t\in K$.

* If $\lambda(\alpha)=t$, every sufficiently late block of $N$
  consecutive digits has **both** an even and an odd position
  of height greater than $t-\epsilon+\eta$.
* If a bilateral word has $H=t$, then in at least one direction
  every sufficiently remote block of $N$ consecutive digits
  satisfies the same condition.

How far out one must go can depend on the individual word.
This gives positive lower Banach density for the two sets of
indices separately on the indicated ray.

## Exact finite graphs in the complement of M

Use the [overlap graph](../2026-12-28-components/interpolation.md#1-the-finite-graphs)
$A(u,k)$ with $4.1<u\le4.312$, $u\notin M$, radius $k$
large enough that $[u,u+e_k]\cap M=\varnothing$. Every bilateral
path has $H\le u+e_k$ and $H\in M$. Hence the graph presents
exactly $X_u$, and all its paths have $H$ bounded strictly below
$u$ by a common bound. Remove vertices and edges outside bilateral
paths. Write $P$ for the strongly connected component containing
all 2s. The following property holds for this **whole graph**.

Consider any path avoiding $P$ on the whole line. If one parity
of its heights is everywhere at most $u-\epsilon$, the
[termination lemma](padded.md) in each direction gives paths to
and from $P$ through any prescribed finite piece, unless this is a
purely periodic exception. Indeed all windows of a terminated word
with $H<u$ are allowed. Keep enough of the original digits to
preserve a fixed vertex when changing either end. Both paths
would place that vertex in $P$.

For a purely periodic exception the same argument works if *any*
departure from this orbit has $H<u$ in either direction. Otherwise
the cycle is isolated even from transient paths in this graph.
Any usable entrance or exit giving a different digit sequence,
continued periodically on the other side, would give a departure
in one of the two directions. The overlap presentation is
determined by the bilateral digits, so agreement everywhere
leaves only the cycle itself.

Omit such isolated exceptional cycles and $P$. On the remaining
bilateral paths there is a **single** $N$ such that each block of
length $N$ sees both parities strictly above $u-\epsilon$.
Indeed otherwise recenter arbitrarily long counterexamples with
a fixed missing parity after shifting and pass to a limit. This
gives an entire low parity in the remaining finite graph, which
was just excluded. The assertion includes paths between different
components of this graph.

## Choosing the graph near a value outside S

By the [dimension bounds](../2026-12-28-split-bounds/README.md),
the exceptional sets $M\setminus S$ and $L\setminus S$ in $J$
have packing dimensions strictly below one. Together with the
[upper interval](../2026-12-28-period-cap/README.md) this puts
$t\in J\setminus S$ below $4.31158$ (use the relative closedness
of $S$ in the ambient range). Since $S$ is closed locally, we can
take $u>t$ arbitrarily close outside $M$. By the
[principal maximum criterion](../2026-12-28-components/support.md#2-principal-heights)
choose $u-t<\epsilon/2$ and $k$ sufficiently large as above so
that the maximum $m$ on $P$ is strictly below $t$. Decreasing $u$
and increasing $k$ preserve the latter strict bound by projection.

Keep this graph for $t'$ sufficiently near $t$ with
$m<t'<u$ and $u-t'>(u-t)/2$. A continued fraction of constant
$t'$ eventually gives a path in the graph. Indeed the heights are
eventually strictly below $u$ with uniform slack. The digits are
eventually ternary, and replacing a finite past far enough back
has uniformly small effect. The path eventually remains in one
strongly connected component, which cannot be $P$. Otherwise
all its bilateral limits have heights at most $m$. In the
remaining graph every late $N$-block has the claimed two visits
above $t'-\epsilon+(u-t)/4$. If this failed arbitrarily late,
a shifted bilateral limit would contradict the result above
for $u-\epsilon$. On an omitted isolated cycle both parity maxima
are $t'$, so use also $N\ge16$ and $(u-t)/4<\epsilon$.

For a bilateral word with $H=t'$ the two eventual components
cannot both be $P$, since a path leaving and returning would be
in $P$ throughout. The same limit argument applies along a
nonprincipal end, and if that end reaches an omitted isolated
cycle the entire word is the cycle. A finite subcover gives $N$
and $\eta$ for every compact $K$ as asserted.

## The other implications

For $t\in S\cap J$, take finite words padded on both sides by
infinite 2s with maxima tending to $t$, by the
[characterization of S](../2026-12-28-components/refinement.md).
Concatenate the finite words in order with runs of 2s of lengths
tending to infinity. Separate the $j$-th word by so many 2s before
it that the total length up to its start is greater than $j$
times the sum of the lengths of the first $j$ finite words.
This gives density one for 2. All positions of the $j$-th finite
word have heights uniformly close to their padded heights by
agreement in both directions to distances tending to infinity.
The separating digits 2 have height below 4, so the limsup is
$t$. This proves 2. Density one implies unbounded constant runs,
giving 3 even for both parities at once. The uniform assertion
above gives $3\Rightarrow1$.

As $S\subset L$ here and $\dim_P((L\setminus S)\cap J)<1$,
Berstein's conjecture is equivalent to 3 holding at every $t\in J$.
It is also enough to verify it on a dense subset. No explicit
bound on $N$ uniform up to $S$ is claimed.
