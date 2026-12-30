# Ordered exits in the two upper ranges

Use the notation of [the support proof](density.md). We prove
on $4.52005\le t<4.528$ that
$$
                     S=L',\qquad M'=M'' ,
$$
where primes denote sets of accumulation points. On this range,
for $t\in M'\setminus S$ the local Hausdorff and packing
dimensions of both $M$ and $M\setminus L$ are $d(t)$.

## Rational checks

The six closed bands in [ordered.json](ordered.json) use units
of $10^{-5}$. Together they give
$$
 [4.52079,4.52310]\cup[4.52390,4.52420]\cup[4.52510,4.52800].
$$
Fix a band $[l,h]$ and $t$ in it. Use an outer graph $Y=A(u,k)$
with $u>t$ close enough and $k$ large enough that all heights
in $Y$ are at most $T=h+10^{-17}$.

Consider an infinite past with two possible futures in $Y$ having
different first digits. We verify the following properties.

1. There is a fraction between the two possible fractions, inclusive,
   represented by a stem followed by a periodic tail. With the given
   past, every position in this replacement has height at most $c<l$.
2. The replacement may also be truncated arbitrarily far out along
   a subsequence and continued by constant 2s with the same bound
   on its new positions. The estimate $c$ is uniform on a band.

For nonadjacent digits use [the strict cuts](density.md#detecting-interior-by-dimension).
For adjacent $d,d+1$, [exits.txt](exits.txt) prescribes the
following finite trees, checked from scratch in [ordered.py](ordered.py).
Each lower endpoint in the file is followed by trees for $d=1,2,3$.
Start at an empty known past. `S` means to prepend one digit in
all four ways in the order 4,3,2,1. `N0` excludes this past. `Ni`
for $i>0$ excludes the side starting with digit $i$.

For all exclusions keep two rational intervals $R,Z$ bounding the
past fraction read backwards and the entire unread future fraction.
Initialize both at $J=[1/5,5/6]$. At digit $k$ replace them by
$$
 F_k(R),\qquad
 J\cap[1/\sup Z-k,1/\inf Z-k]\cap(-\infty,T-k-\inf R].
$$
An empty interval suffices for exclusion since these conditions
are necessary at each step. Read the known chronological past
first. For an excluded next digit we also allow an exhaustive
extension through 16 more digits, requiring all branches dead.

A leaf `Yi a p j` gives the fraction with expansion $ap^\infty$,
where `-` denotes the empty stem, $p$ has even length, and the
first digit is $i$. If $i=d$, verify that this is a lower bound
for all futures beginning with $d$. If $i=d+1$, verify it is an
upper bound on that side. These suffice by disjointness and order
of digit cylinders. An improvement at digit index $m\ge1$, counting
from zero, means a larger digit at even $m$ and smaller at odd $m$
for the lower bound, with inequalities reversed for an upper bound.
Exclude every such first improvement, including the 16-digit test above.

More precisely, let $b$ be the shortest repetition of $p$ of length
at least 32. Apply the test to $ab$ with the specified past, then
to one more period with past $b$ alone, dropping earlier restrictions.
For every later period the same $b$ is available and the parity
is identical. This proves the full infinite comparison.

Test the new positions in
$$
              ab\,p^n\,b\,p[0:j]\,2^\infty,\qquad n\ge0,
$$
where $p[0:j]$ has length $j$. For $ab$ use the specified past
and a right exterior starting with $b$. For each middle period
use $b$ on both sides. For the final $b\,p[0:j]$ use past $b$
and the first 40 twos as the right exterior. Each fraction uses
$J$ after the available digits. All positions have an upper bound
strictly below $l$, including the final 2s. The minimum slack over
the six bands exceeds $8\cdot10^{-6}$. Pass to the limit at each
site to include the infinite version.

## Consequences

At any such split the past can be continued inside $Y$ to the
all-2 cycle. In the strict case take a padded version still between
the futures. At retained sites the length-$k$ minima of the
outward arm are intermediate by order of the disjoint cylinders.
The other arm is unchanged. In the equality case choose the padded
version agreeing through at least $k$ digits with the old future
which it limits to. This preserves every retained edge test.
For added sites the actual height bound suffices. All statements
apply after reversal too.

At $t\notin S$ choose the graph as in the last paragraph of
[density.md](density.md), with principal maximum below $t$ and
all near-$t$ maximizing vertices outside the principal component.
In a direction without a path to that component the continuation
is now **unique**, since a split would give a path to the 2 cycle.
Further, every nonprincipal component supporting cycles is a
simple cycle. Otherwise it branches internally in both directions
and hence communicates with the 2 cycle. Every sufficiently close
Lagrange value comes from one of these finitely many cycles by the
[eventual-component argument](../2026-12-28-components/support.md#4-the-exceptional-height-sets),
so $t\notin L'$. Conversely $S\subset L'$ here by density of
the interior. For $M'$ outside $S$ the
[one free arm proof](../2026-12-28-bands/local.md#one-free-arm)
applies unchanged except that the maximizing digit may be 3 **or 4**.
Indeed the graph contains $X_t$ and its principal component lies in
$X_t$, with dimension strictly larger than any other component.
The required uniform new-site bound and the eventual periodicity
of the fixed arms were just verified, the latter by uniqueness
in a finite graph. This gives the local dimension assertion and
$M'=M''$ there. On $S$ the latter follows from density of intervals.

For points of the stated range not in the six bands, use the
[interval through 4.5207942](../2026-11-23-right-of-452/README.md)
and $[4.52173315,4.52762938]\subset L\cap M$ from
[Yamada, Theorem 1.2](https://arxiv.org/pdf/2612.39774#page=4)
(see also [the pinned proof](../../upstream/Markov_interior/old/PROOF.md)).
Both are contained in $S$ by [density.md](density.md).
Thus the two identities hold throughout. None of the ordered
exit checks by itself certifies an interval of spectral values.
