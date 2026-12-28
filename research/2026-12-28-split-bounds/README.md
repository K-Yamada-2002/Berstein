# Keeping the interval forced by a split

28 December 2026 UTC. Base `e239700d2ec1c969a2eeb56bb4d05e23f3f6b215`.
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
This is an upper bound on exceptional sets. It does not eliminate a gap.

## Theorem

Use the classical spectra on positive integer digits. Let $J=[4.1,4.52]$
and $X_t$ be the shift of bilateral sequences with all Perron heights
at most $t$. Write $d(t)$ for the Hausdorff dimension of the set of
one-sided fractional continued fractions of $X_t$. Let $S$ be the set
where $d$ is nonconstant on every neighborhood. Let $G(t)$ denote
irrationals of Lagrange constant exactly $t$.

* On $S\cap J$ one has $\dim_H G(t)=\dim_P G(t)=d(t)>11/20$.
* On $J\setminus S$ one has $\dim_P G(t)<.04$.
* In the whole target,
  $$
       \dim_P((L\setminus S)\cap J)<.08,\qquad
       \dim_P((M\setminus S)\cap J)<.714 .
  $$

Here $\dim_P$ denotes packing dimension. In particular Berstein is
equivalent to the assertion $\dim_H G(t)\ge 1/25$ for every $t\in J$.
One may also use packing dimension. The strict alternative above
allows equality in this test.

The [support proof](../2026-12-28-components/support.md) gives the
first assertion and $S\subset L$. If $J\subset L$ then $J\subset S$,
since otherwise a relative subinterval of $J$ lies in $L\setminus S$,
contradicting the third assertion. It remains to prove the two small-set
bounds.

## What the computation has to show

Use the [finite graphs and cut argument](../2026-12-28-components/interpolation.md).
For $t\notin S$ take a threshold $u>t$ arbitrarily close to $t$
and a sufficiently large radius $k$. In this graph edges on words
of length $2k+1$ require that the least possible central height on
the alphabet $1,2,3,4$ be at most $u$. Every bilateral path has actual
heights at most $u+e_k$ with $e_k\to0$. The principal component,
containing the constant 2 cycle, can be chosen to have maximum less
than $t$ by the support proof.

By the [ten-rule inclusion](../2026-12-28-period-cap/README.md)
and the [earlier dimension dichotomy](../2026-12-28-components/refinement.md)
we need only $t<4.31158$. Take $u+e_k<4.31158$. The digit 4
cannot occur on a bilateral path, since its height would be at least
$4+2/5$. Outside
$$
                     I=[4.127328,4.216371]
$$
the [short past separators](../2026-12-28-crossings/separators.md)
give only simple cycles among the recurrent nonprincipal components.
For $t\in I$ we prove a uniform upper bound strictly below
$\sigma=1/25$ on the upper box dimension of the digit projections
of each nonprincipal recurrent component.

Fix such a component. There is a reading direction in which **no**
split in it admits a continuation ending in $2^\infty$, strictly
between two possible continuations, with every inserted site at
height at most $u$ for all incoming pasts in the component at
that vertex. Otherwise the two cuts would connect the component
to the constant 2 cycle in both directions. The interpolation at
old sites uses the minimum for each edge, without any error term.
Take $k$ so large that we can use the last 22 digits of the vertex.
A 1/3 split would admit $2^\infty$, so the only splits are 1/2 and
2/3, with both children present.

## Necessary and sufficient intervals

[check.cpp](check.cpp) subdivides $I$ into closed bands $[a,b]$,
with shared endpoints, and the past into suffixes $p$ in the reading
direction. We apply a leaf with $t\in[a,b]$, taking
$u+e_k<t+10^{-18}$. In particular the lower threshold $a$ is safe
for insertion and the upper threshold $b+10^{-18}$ is safe for
necessary tests. This applies also at the right endpoint of $I$.

Let $F_j(x)=1/(j+x)$ and $K=[.263,.792]$, invariant with
disjoint first-digit images. In a state $(R,Z)$, $R$ encloses
the incoming fraction read backwards, and $Z$ bounds the as yet
unread fractional tail in the forward direction. Reading $j$
updates these simultaneously by
$$
 R\gets F_j(R),\qquad
 Z\gets K\cap[1/\sup Z-j,1/\inf Z-j]\cap(-\infty,T-j-r].
$$
Indeed the old tail equals $F_j$ of the new tail and the height
at the digit is the digit plus the incoming fraction plus the new
tail. Always round $R$ outwards.

* For a necessary test use $r=\inf R$, $T=b+10^{-18}$ and round
  $Z$ outwards. Start with $(K,K)$ before reading $p$.
  `possible` may rule out a continuation if **all** extensions
  through ten more digits fail this test. Early return of true
  only keeps a possibility.
* To test an insertion begin with the current $R$ and reset $Z=K$.
  Use $r=\sup R$, $T=a$ and round $Z$ inwards. If $Z$ contains
  the enclosure of $\sqrt2-1$ at the end, the tested word
  followed by all 2s works for every incoming fraction in $R$.
  Read the inclusions back from that tail, using that the height
  at each further 2 is less than 4. Old sites need only interpolation.

At a split $j,j+1$ seek such an insertion $A$ starting with $j$
and another $B$ starting with $j+1$. We use the same letters for
their fractional values. **Every** actual continuation at this
split satisfies
$$
                            B\le z\le A.
$$
For example if a $j$-continuation were greater than $A$, the
insertion $A$ would lie strictly between it and any $(j+1)$-continuation.
The other inequality follows in the opposite order. Use an endpoint
of $K$ if the corresponding search finds nothing. The search prefers
small $A$ and large $B$ but no extremality is needed.

Intersect $Z$ with this entire bracket and propagate the intersection
through **all** later digits, including later splits. The
[earlier estimate](../2026-12-28-components/refinement.md) used
common prefixes on the two children. Residual constraints within
such prefixes can still affect the cost of a later split.

## Stopping costs

For a prefix $v$ let $q_v$ be its continuant, and use scale
$q_v^{-2}$. At every initial split we want a prefix-free list of
nonempty successors of lengths at most 30 covering the tree, with
sum of relative scales raised to $\sigma$ at most $.999999994$.
The list may depend on the actual tree. When only one digit is
available we may always read it directly.

Work after the first 26 digits. The ratio of the previous continuant
to the current one lies in $K$ even before reading $p$, since
it starts at 0 and four updates $F_j$ from $[0,1]$ already give
$[5/19,19/24]\subset K$ as an enclosure. The same $R$ as for the
incoming infinite fraction therefore encloses the finite ratio $x$.
The next weight multiplier is $(j+x)^{-2/25}$.

At an extension $w$ let $c(w)$ be the computed upper bound on
its relative weight from the initial split. The function `cut`
bounds the cost after a **nonempty** extension by the following
finite induction.

1. At any stage one can stop and pay $c(w)$. In particular this
   is the fallback at the depth or visit limits.
2. Consider every possible singleton successor and every possible
   adjacent split. Take the maximum of their bounds, or zero if
   none is possible. For a singleton use the recursive bound on
   that child. It may be skipped if even its stopping cost cannot
   increase the current maximum.
3. For a split `paircost` takes the sum of its two bounds **with
   the bracket imposed**. If either is zero, the split cannot
   occur. Zero never bounds a nonempty tree, since all weights
   are positive. A failure of the necessary test also removes
   that alternative.
4. Take the smaller of the maximum and $c(w)$. At the initial split
   itself require the sum for its two children, with **no** option
   to pay the empty-word cost.

Changing the search budgets only changes where the fallback is used.
The proof applies for any budget remaining at entry to a recursive
call. A failed attempt at the initial split requires another bound
or subdivision. In the latter case `solve` uses both closed halves
of the threshold interval or prepends all three possible digits to
$p$. Reaching the subdivision limit without a proof would terminate
with nonzero status.

[All leaves passed](result.txt). The largest costs for 1/2 and
2/3 were $999999994/10^9$ and $999998794/10^9$ respectively.
The singleton cost is at most $1.263^{-2/25}<.99$.
Since one step grows a denominator by at most $4^{30}$, the
same lists have total weight at most 1 at a **uniformly smaller**
exponent $\sigma'<\sigma$, taking
$.999999994\,4^{60(\sigma-\sigma')}<1$.
The [stopping argument](../2026-12-28-components/interpolation.md#2-from-a-tree-estimate-to-an-upper-dimension)
gives the upper box bound $\sigma'$ in this direction. Reversing
the words preserves continuants, so both projections have this bound.

## Rounding and finite data

The grid for the intervals is $Q=10^{18}$. Reciprocal endpoints
for a positive integer $x$ in these units are
$\lfloor Q^2/x\rfloor$ and $1+\lfloor(Q^2-1)/x\rfloor$.
The enclosure of $\sqrt2-1$ has width $1/Q$ and is checked by
squaring. The search for a bridge tries to reach length 22, with
up to six extra digits, and allows shorter insertions. After 500
visits it may fail to give a bound. This never rejects any path.

For the weight multiplier put $g=10^4$, $D=10^9$,
$i=jg+\lfloor g\inf R\rfloor$. The code chooses an integer $v$
with
$$
                        i^2(v/D)^{25}\ge g^2.
$$
Starting at $i^2\,2^{60}$ it multiplies by $v/D$ 25 times,
taking the floor each time, and checks the result against
$g^2\,2^{60}$. This is sufficient even if the least such $v$
is missed. Thus $v/D$ bounds the multiplier from above.
Accumulate products rounding up in units $1/D$. The largest
intermediate for the powers is at most $(4g)^2\,2^{60}D<2^{121}$.
Squares and checks for the reciprocal and square root are below
$4Q^2$. Both use signed 128-bit arithmetic. Remaining interval
operations involve magnitudes below $5Q$, and weight products
including rounding are at most $D^2+D$, within signed 64 bits.

## Passing to heights

[pressure.py](pressure.py) uses the
[integer convex interpolation check](../2026-12-28-components/refinement.md#from-the-graph-estimates-to-heights)
on two lists of necessary bans. All the individual lower bounds
are in [pressure.json](pressure.json). Each is checked against
the ceiling before the pressure calculation. On the grid with
48 subintervals, after 28 steps the upper operator takes the
resulting vector to at most the indicated multiple of itself.

|Ceiling|Bans|States|Multiple|Strict upper bound|
|---|---:|---:|---:|---:|
|4.216372|19|87|.99998234015|.674|
|4.31158|21|71|.99992229635|.685|

For $t\in J\setminus S$ use an open neighborhood in which the
same outer graph applies and the maximum on its principal component
lies below the neighborhood. See the [component argument](../2026-12-28-components/support.md#4-the-exceptional-height-sets).
Generating expansions for Lagrange constants there eventually follow
one nonprincipal component. At the centered limit both arms belong to
the projections of that component. This gives $\sigma'$ for the
level sets and $2\sigma'$ for the local Lagrange values. A centered
Markov representative has at least one end eventually in a
nonprincipal component. Thus on $I$ use $.674+\sigma'$ after
fixing a finite middle and both eventual components. Elsewhere
use $.685$ since the nonprincipal end is eventually periodic.
The two alternatives apply to the chosen graph for each $t$.
Countable stability of packing dimension and a countable subcover
give the stated strict uniform bounds.

## Replay

From the repository root with a C++17 compiler supporting `__int128`
and Python 3.12.2, run

```sh
set -eo pipefail
d=research/2026-12-28-split-bounds
w=$(mktemp -d)
"$CXX" -std=c++17 -O3 -Wall -Wextra "$d/check.cpp" -o "$w/check"
"$w/check" | diff -u "$d/result.txt" -
python3 -BS "$d/pressure.py" | diff -u "$d/pressure.json" -
```

See [experiments and replay](experiments.md). The remaining issue
for this approach is to rule out a whole open interval of constant
$d$ in $J$. The small upper bound alone does not do this.
