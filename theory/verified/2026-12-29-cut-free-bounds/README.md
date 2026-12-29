# A sharper bound on the exceptional components: propagate the cut-free bracket

Independent review of owner PR #152 at fixed revision
`7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50`,
[original proof](https://github.com/K-Yamada-2002/Berstein/blob/a90ba64b1bbe0b1383c91587605b3a3d4f67d917/research/2026-12-28-split-bounds/README.md).
This is a dimension bound, **not** an interval inclusion, identification
of a genuine gap, or proof that every nonprincipal component is simple.
All necessary data are checked independently below.

Let $J=[4.1,4.52]$, $d(t)$ be the Hausdorff dimension of the fractional
one-sided tails in $X_t=\{H\le t\}$, $S$ the support of variation of
$d$ in $I=(4.082,4.52173)$, and $G(t)$ the set of irrationals whose
Lagrange constant is $t$. Then on $J\setminus S$,
$$
\dim_P G(t)<1/25,qquad
\dim_P((L\setminus S)\cap J)<.08,qquad
\dim_P((M\setminus S)\cap J)<.714.
$$
In the first inequality the exceptional exponent can be taken uniformly
at most $1/25-10^{-9}$. On $S\cap J$ the earlier verified dichotomy
gives $\dim_H G(t)=\dim_P G(t)=d(t)>11/20$. Thus Berstein's conjecture
is equivalent to $\dim_H G(t)\ge1/25$ at every $t\in J$, or the same
criterion using packing dimension. This equivalence leaves open the
possibility of points outside $S$, including the unresolved small
bands of the ordered-exit theorem.

## 1. Where the new proof is needed

Use the [verified finite-cut dimension dichotomy](../2026-12-28-component-dichotomy/proof.md)
and [component refinement](../2026-12-28-component-refinement/proof.md).
For $t\in J\setminus S$ there is an arbitrarily close threshold $u>t$
and overlap radius $k$ as large as wanted with all legal bilateral
paths of height $\le u+e_k$, $e_k\downarrow0$, and the principal
(all-2) component's maximum strictly below $t$. The nesting argument
preserves this strict inequality. No assertion is made that such an
outer graph equals $X_u$.

The verified interval in main (PR #164) gives
$[4.311576607154473969,4.52]\subset L\cap M$. It lies in $S$ by
the earlier exceptional packing bound and relative closedness of $S$.
For a point outside $S$ we can choose $u+e_k<4.31158$.
No bilateral path then has digit 4: digits larger than 4 are excluded
by their own heights, and for digit 4 both fractional arms would be
at least $1/5$. All relevant paths are ternary.

Outside the hard band $[4.127328,4.216371]$ the
[verified short-past separator menu](../2026-12-28-crossings/separators.md)
and [ordered-band proof](../2026-12-28-ordered-bands/proof.md) already give
simple cycles for nonprincipal recurrent components. The new checker
covers the entire closed hard band, not just a discrete mesh.
There is some direction with no split in a nonprincipal recurrent SCC
admitting a finite outgoing cut to an all-2 tail: otherwise two cuts
in opposing directions at vertices of the SCC connect it to the
principal component by the verified two-cut interpolation lemma.
At a 1/3 split, the all-2 tail would itself be a strict intermediate
cut with every new height below 4, so only singletons and adjacent
binary forks can occur in the cut-free direction.

## 2. Necessary intervals, sufficient bridge search, and cut-free bounds

Put $K=[.263,.792]$, an invariant compact tail hull on digits 1,2,3
with disjoint first-digit images. The checker uses outward-rounded
dyadic endpoints on $U=2^{60}$. Let $R$ enclose the backwards
fraction of the incoming past and $Z$ the remaining unread forward
fraction. On reading $j$, let $F_j(x)=1/(j+x)$; update
$$
R'=F_j(R),\qquad Z'=K\cap[1/\sup Z-j,1/\inf Z-j]\cap
(-\infty,T-j-r].
$$
For necessity round both reciprocal intervals outwards and use
$r=\inf R$. Every actual continuation at height $\le T$ survives.
For a bridge, start with the same outward $R$ after the incoming
suffix but reset $Z=K$; round $Z'$ inwards and use $r=\sup R$.
Working backwards from any residual in the resulting interval proves
that the entire new finite prefix obeys the cap for **all** pasts
sharing the suffix. A final interval containing the rational enclosure
of $\sqrt2-1$ permits padding by $2^\infty$, with subsequent heights
below 4. A finite search or lookahead failure never proves that an
infinite feasible continuation exists.

For an adjacent split $j,j+1$, seek a sufficient bridge $A$ starting
with the smaller digit (fractionally larger side), and a sufficient
bridge $B$ starting with the larger. In a cut-free direction where
both children really occur, every actual tail is in $[B,A]$:
if one on the smaller-digit side is $>A$, then $A$ lies strictly
between it and every larger-digit child, giving a forbidden cut.
The other bound is symmetric. These cuts preserve the original
outer graph's local-minimum comparisons at retained sites by the
verified interpolation argument; the bridge heights are safe at
all new sites. Equality causes no problem: our bracket is closed.
If no bridge is found, use the corresponding hull endpoint.
The same bracket is inherited and propagated through **all later
digits and splits**, rather than being discarded when a new fork occurs.
This is the substantive difference from short forced-prefix bounds.

Threshold cells are closed with exact dyadic endpoints. Lower cap is
the rounded lower endpoint $a$, upper cap the rounded upper endpoint
$b+2/U$. For a true $t$ in the cell, choose $u+e_k<t+2/U$
and $u>t$, possible above. New sites of every bridge are therefore
below $u$. The checker starts from both copies of $K$ before each
incoming suffix, and all suffix refinements prepend all three digits.
Bisections share endpoints and do not omit any real parameter.

## 3. Prefix-free stopping weight, independently checked

At a node with a known nonempty prefix sufficiently far from the root,
the current finite denominator ratio $q_{m-1}/q_m$ lies in the same
outward interval $R$ as the backwards infinite fraction. Indeed after
four digits this finite ratio lies in $[5/19,19/24]\subset K$,
by starting with $[0,1]$ and iterating all three maps' common hull;
then apply the known suffix. Initial finitely many digits do not
affect dimension. The quotient of successive continuants is $j+r$,
so the relative weight multiplier at exponent $s=1/25$ is
$(j+r)^{-2/25}$.

The independent program uses bin number
$i=jG+\lfloor G\inf R\rfloor$, $G=2^{14}$, and weight scale
$W_0=2^{30}$. Every upward multiplier $v/W_0$ is checked via
$$
i^2(v/W_0)^{25}\ge G^2.
$$
A floating suggestion is never accepted without this integer test:
starting from $i^2 2^{60}$, multiply 25 times by $v/W_0$, rounding
down each time, then demand at least $G^2 2^{60}$. Intermediate
products are below $2^{124}$. Products of successive multipliers
are rounded upwards. Reciprocal cap arithmetic is below $5U$ in
signed int64 and $4U^2$ in signed int128.

For a real no-cut tree, at each nonempty relative prefix $w$,
either stop with its certified upper weight $c(w)$, or advance.
Only a singleton or adjacent pair can be the next children. For every
candidate adjacent pair, impose its cut-free bracket, propagate to
both children, reject the pattern only when some child is provably
empty (or its finite necessary lookahead is empty), and add the two
cover bounds. For a singleton use its recursive bound. The maximum
over these mutually exclusive patterns is an upper cost covering the
unknown actual tree; the minimum of it and $c(w)$ allows stopping.
Initially require the two-child sum, not the empty-word stopping
alternative. This proves by finite induction a prefix-free stopping
list for every actual tree. Budget exhaustion always permits a stop
and never excludes a path. Choose a large overlap radius so the graph
vertex determines any tested suffix. Recursion advances by one letter,
with horizon 32, so the overshoot in each compressed step is bounded.

The separate dyadic implementation verified **136,798 + 43,813**
complete leaves for splits 1/2 and 2/3, with maximum past lengths 15
and 13, subdivision depths 24 and 20, and soft horizons 28 and 24.
The respective worst accepted weights were
$1073741205/1073741824$ and $1073740892/1073741824$.
The maximum is $<1-5\cdot10^{-7}$. The same stopping lists work at
$s'=1/25-10^{-9}$: reducing the exponent costs at most
$4^{64\cdot10^{-9}}<1+10^{-7}$, since every list word has at most 32
digits. Their weight sums stay strictly below 1. Repeat the lists at
successive vertices and stop when scale $q^{-2}$ first crosses a given
small $h$; bounded overshoot gives each such weight at least a fixed
multiple of $h^{s'}$ and total weight at most a constant.
The count of covering cylinders is $O(h^{-s'})$. Thus both
projections of each nonprincipal recurrent SCC have upper box
dimension $\le s'$, using continuant reversal, as in the earlier
verified stopping proof.

## 4. Absolute pressure and the spectra

The independent exact guard and pressure checker combines the owner's
necessary words with additional necessary ternary windows. Each
reported ban is checked by an exact rational fractional-map maximum
of lower heights over the hull $K$; any unresolved short ban is
tested in every two-letter context at both ends. The pressure
calculation uses a proper-prefix automaton, discards states without
infinite continuations (iterated deletion of states without a live
outgoing edge), a separate 96-bin convex interpolation mesh and
upward weights found by exact integer power comparison.
Since the true continuation weight sum is a convex function of the
starting denominator ratio (each summand is the negative power of a
positive affine function), interpolation of upper bounds is valid.
The positive upper operator sends a strictly positive vector to an
entrywise smaller vector. Iterating and using the usual cylinder cover
gives strict pressure negativity and hence a strict upper dimension.
The outputs give:

| required ceiling | verified bound on arm dimension | surviving states | max ratio / $2^{48}$ |
|---|---|---:|---:|
| 4.216372 | $<.674$ | 237 | 281444250849232 |
| 4.31158 | $<.685$ | 240 | 281160767323773 |

Take $u+e_k<4.216372$ for $t$ in the closed hard band and
$u+e_k<4.31158$ elsewhere below the known interval. For a small
neighborhood of $t\notin S$ the fixed outer graph has principal
maximum below that neighborhood. Every Lagrange generator in the
neighborhood eventually stays in a nonprincipal SCC. Its centered
limits have both arms in a nonprincipal SCC, hence the height set
has packing dimension at most $2s'$. A Markov representative
cannot have both ends eventually in the principal component; fix
its finite middle and the SCCs. Its two arm dimensions are at most
$s'$ and .674 in the hard band, or 0 and .685 in the remaining
simple-cycle range. This gives the uniform bound
$\max(.674+s^{\prime},.685)<.714$ (finite-prefix maps and the sum are
Lipschitz on compact tails). Countably many middles, graphs via a
countable neighborhood cover, and countable stability of packing
dimension justify the global exceptional bounds. No assertion is
made about the upper box dimension of closures. The exact $G(t)$
criterion then follows from the earlier dichotomy and the fact that
an interval of Lagrange values cannot be contained in a packing set
of dimension $<1$.

## Fresh checks and reproduction

From this directory (C++17 with signed 128-bit integers, Python 3 with
assertions enabled):

```sh
set -eo pipefail
w=$(mktemp -d)
g++ -O3 -std=c++17 -Wall -Wextra owner-check.cpp -o "$w/old"
"$w/old" | diff -u owner-reference.txt -
g++ -O3 -std=c++17 -Wall -Wextra bracket_independent.cpp -o "$w/new"
"$w/new" 25 32 60 24 24 31 650 10 | diff -u independent.txt -
python3 -BS pressure_independent.py 4.216372 .674 4.31158 .685 | diff -u pressure-independent.json -
```

The original source replay matched byte-for-byte in 59.34 s; the
dyadic bracket checker completed independently in 108.86 s with
different arithmetic, bridge-order search, stopping horizon, caching,
and continuous threshold subdivision (not an alternative compiler
alone). The separate pressure check took 12.84 s. Original pressure
script was also replayed in the pinned owner checkout, matching its
receipt. The independent package needs no unreviewed owner dependencies.
All times are fresh wall-clock values. No Lean result or new interval.
