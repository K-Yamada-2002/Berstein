# Interpolating inside a finite graph

Read $[0;d_1,d_2,\ldots]$ outwards and use $F_d(x)=1/(d+x)$.
We work on $I=(4.082,4.52173)$.

## 1. The finite graphs

For threshold $u\in I$ and radius $k$, use a graph $A(u,k)$
with vertices the words of length $2k$ on $1,2,3,4$ and edges
given by overlaps of length $2k-1$. Allow an edge if the **minimum**
central height of its length-$(2k+1)$ word, over arbitrary infinite
completions on the alphabet, is at most $u$. Label by the center.
The completions used to test one edge need not work at any other
edge. All words in $X_u$ give paths. A path in the graph has
height at most $u+e_k$, for some $e_k\to0$ independent of $u$,
by the usual CF cylinder diameter bound. We only need the graphs
for sufficiently large $k$, with $u+e_k<4.52173$.

Call the strongly connected component containing the constant 2
cycle the principal component. In a component $C$ supporting a
cycle, a forward split at a vertex means two paths in $C$ whose
next **appended** digits differ. Use the last digit of the edge
in this definition. In reverse use the first digit. Reading the
center instead only shifts the labels by $k$ on a bilateral path.

A cut at this split is possible if we can replace the continuation
by a fixed word followed by all 2s, with fractional value strictly
between two possible continuations, and with every height in the
new part at most $u$. Our tests below guarantee this for all pasts
compatible with the vertex. They are unconditional in the past
except where its last digit must be 3 or 4.

**Two cuts imply $C$ is principal.** Suppose a forward cut and
a backward cut occur anywhere in $C$. Join the vertex of the
backward cut to the vertex of the forward cut by a finite path
in $C$, choosing it long if necessary. The resulting word $V$
starts and ends with the two complete vertex words. We can use
each of the two actual incoming continuations and each of the
two actual outgoing continuations independently. All four
combinations are bilateral paths in the same component.
Replace both tails by the cuts.

At every site of $V$, the new infinite outward fractional tails
on each side are intermediate between the two old choices, by
strict monotonicity of a fixed CF prefix. This comparison also
holds, weakly, for the **lower bounds computed with just $k$
digits on each side**. Indeed different length-$k$ digit cylinders
are disjoint and ordered on the bounded alphabet, and equal
cylinders give equal lower bounds. The minimum used for an edge
is a sum of the two separate lower bounds plus the digit, since
the two completions are independent. Hence it is at most the
old minimum for one of the four combinations, which may depend
on the site. It is at most $u$, without paying any $e_k$ error.
At new sites the actual height suffices. The resulting path
is in $A(u,k)$ and goes from all 2s through $C$ back to all 2s.
This proves the claim.

Thus for every component other than the principal one there is
a direction with **no possible cut at any vertex**. The same
conclusion holds for trees of continuations in that direction
starting from any vertex, since every later prefix ends at a
vertex of the same component.

## 2. From a tree estimate to an upper dimension

Write $Q_w$ for the continuant of a word $w$ and $\ell_w=Q_w^{-2}$.
For any nonempty prefix let $x$ be the ratio of its previous
continuant to its continuant. On this alphabet $1/5\le x\le1$.
At an extension by $w$ the denominator multiplier is $b/5$
or larger, where one starts with $(a,b)=(1,5)$ and replaces
$(a,b)$ by $(b,a+db)$ for each digit $d$ of $w$.
This follows by the recurrence and positivity.

Suppose that a cut-free tree after its first digit can always
be advanced in boundedly many digits by a finite prefix-free
list of successors covering every infinite path, and that the sum
of the relative $\ell^\sigma$ weights is at most 1. This includes
the one-child case. Stop when $\ell$ first falls below $h$
in this compressed tree. The stopping words have
$\ell\ge c h$ with $c>0$ independent of $h$, since both step
length and alphabet are bounded. The tree stops at finite depth
by the Fibonacci bound. Total weight is bounded by the initial
constant, so there are $O(h^{-\sigma})$ stopping words. The
ordinary first crossing has no more possibilities.

These counts apply in the other reading direction as well.
For any $R\ge1$ the number of path words with
$\log Q_w\in[R,R+1)$ is $O(\exp(2\sigma R))$ by the
ordinary stopping count and the uniformly bounded number
of additional digits in a log interval of length 1. The
continuant of a reversal is unchanged. Finite vertex choices
and at most $2k$ boundary letters for changing label conventions
only change the constants. Thus both one-sided projections have
upper box dimension at most $\sigma$.

## 3. Ternary components

For a component using only digits $1,2,3$, apply the
[verified ternary bridge bounds](../../theory/verified/2026-12-27-pressure-support/proof.md#cut-definitions-and-independent-finite-guards).
A 1/3 split has a cut at $2^\infty$. For the other splits,
unless a cut is possible the two branches have forced extensions
$113,231$ or $213,331$, respectively. In particular there are
no extra branches between a split and the forced ends. The
previous denominator ratio is at least $1/4$ here. The
relative weights with $\sigma=4/25$ sum to less than 1 in
either case. The ternary checks apply to the actual bilateral
words used at the cuts. For an interior site the graph still
uses the four-digit lower bound as in Section 1.

There is a stronger conclusion when
$$
  4.082<u\le u+e_k<4.116
  \quad\text{or}\quad
  4.217<u\le u+e_k<4.32.
$$
Use the [arbitrarily long ternary bridges](../../theory/verified/2026-12-27-pressure-support/proof.md#better-cuts-in-restricted-ranges).
In either range the actual words in the component satisfy
the required necessary bans. At each possible adjacent split
there is a specified side on which, in the absence of cuts,
all continuations must agree for any fixed prescribed number
of digits. To see the quantifier, for a given number $h$ choose
a finite bridge close enough to the corresponding greedy
extremum, retaining the uniform bound on its internal sites.
Any tail on that side differing in the first $h$ digits would
then admit a cut. Consequently that child gives only a single
infinite digit continuation if there is no cut for any $h$.
A nonsimple strongly connected component cannot have such a
child, since its terminal vertex can reach a split and both
choices there extend indefinitely. Therefore every nonprincipal
component supporting cycles in these ranges is a simple cycle.

## 4. Components containing a 4

The [integer and rational checks](four.py) give the following
bounds. All infinite tails belong to $J=[1/5,5/6]$, invariant
under each of the four digit maps. The four images are disjoint.
The height ceiling $4.52173$ excludes
$$
 14,\ 41,\ 24,\ 42,\ 343,\ 31313.
$$
For the first four use the height at 4 with a neighbor at most
2. For $343$ use the two 3-leading minima at the 4, giving
$4+12/23>4.52173$. For $31313$ use the two 13-leading minima
at the middle 3. A transition between a 3 and a 4 forces height
at the 4 at least $310/69>4.49$ by using one 3-leading arm and
an opposite arm starting with 3, 43 or 44. Thus the only
component involving a 4 below this transition bound is the
constant 4 cycle, unless the outer error allows the transition.
We take $e_k<310/69-4.49$, so every component using 4 and
another digit has $u>4.49$.

Here is the cut test in such a mixed component. A split between
1 and 3 or 4 is cut by $2^\infty$. A split between 2 and 4 is
cut by $32^\infty$, using the known previous digit 3 or 4.
In particular there are at most two children at every cut-free
node. Each row below gives a continuation obtained by appending
all 2s to the displayed word. If a tail on the tested side
has any other allowed beginning of the indicated length,
the continuation lies strictly between that tail and every tail
on the opposite side of the split.

|Split|Tested side|Word before the 2s|Forced if no cut|
|---|---:|---|---|
|1/2|1|1133|113|
|1/2|2|23111|231|
|2/3|2|21312|2131|
|2/3|3|331|33 or 34|
|3/4|3|31312|31312|

The comparisons check every prefix avoiding the stated six bans.
Safety of the new words follows by enclosing all 3 sites with
the known internal digits, 32 further 2s and free exteriors in
$J$. Only the last row uses the prior digit 3 or 4 in this
table. The bound on a 1 or 2 site is $2+2\max J<4$.

In the 2/3 row if **both** 33 and 34 occur on the 3 side,
there is a further 3/4 split immediately after that 3.
Its 3 branch forces 31312, and its 4 branch must continue
with 4 by the bans on 41, 42 and 343. Thus the successor
list at the original split is $2131,331312,344$.
The five possible lists and upper bounds for their weight
sums at $\sigma=4/25$ are in [four.json](four.json).
The largest is at most $999972959382/10^{12}<1$.
This proves the asserted dimension bound for every
nonprincipal component by Section 2.

## 5. Two absolute pressure bounds

The all-2 component contains the full ternary subshift avoiding
13 and 31. Indeed its heights are strictly below 4, and one
may join arbitrary pieces by 2s. The
[earlier integer pressure check](../../theory/verified/check-binary-pressure.py)
gives dimension strictly above $11/20$ for that subshift.
For the upper bound, every path under consideration avoids
14, 41, 24 and 42. [four.py](four.py) bounds the sum over
80-digit extensions with just these four bans of the relative
weights $\ell^{18/25}$ by $556181096263/10^{12}<1$,
uniformly in the previous digit and denominator ratio.
The ratio update is $x\mapsto1/(d+x)$, with weight
$(d+x)^{-36/25}$. At each of 128 closed ratio bins, take
an integer upper bound on the weight and the maximum of
the preceding iteration over every reachable bin. Digit 3
as the fictitious preceding digit permits any first digit.
Iteration gives exponential decay at $18/25$ and hence a
strict dimension bound below $18/25$ by the elementary
exponential upper bound on continuants. All three pressure
bounds concern the digit projections, not the height images.
