# A finite certificate for an isolated accumulation somewhere in a window

Use the [graph conventions](graphs.md). For every open interval
$I\subset(0,\infty)$ we show the equivalence
$$
 I\cap(M'\setminus M'')\ne\varnothing
 \quad\Longleftrightarrow\quad
 \text{the finite test below succeeds for some inputs in } I .
 \tag{2}
$$
A prime denotes the set of accumulation points in the real line.
The result is a reduction. Neither existence of a successful
certificate for the classical spectra nor universal failure is claimed.

## Test

Take rationals $a,b$ with $[a,b]\subset I$, $a<b$.
Present $Y=X_b$ by the finite overlap test with maximum strictly
below $b$ described in [the previous proof](graphs.md#the-two-thresholds).
Use a large enough block recoding and a set of marked vertices such that

* the site at every marked vertex has height strictly above $a$ for
  every bilateral path through it,
* the subgraph avoiding the marks has maximum strictly below $a$
  if it has any bilateral paths.

Use the minimum at each marked vertex and the maximum on the
remaining shift to certify these conditions, trimming finite
dead ends before the latter test. Minima use the reversed digit
preferences. These tests imply $a\notin M$. A path has $H>a$
exactly when it visits a mark. A cyclic component is **low**
if $p_C<a$, and **high** if $p_C>a$.

Impose three conditions.

1. If there are high cyclic components, each is simple and all
   their maxima equal the maximum $p$ of $Y$.
2. On **every** bilateral path with two low ends and at least
   one mark, all cyclic components visited are simple. This
   includes components visited only for a finite time.
3. **Some** such path visits at least three distinct cyclic
   components, counting both end components.

An end means the component eventually followed in that direction.
For 2 and 3 it is enough to take paths in the finite acyclic graph
of components, starting and ending at low cyclic components, and
visiting a component containing a mark. Indeed within a strongly
connected component we can visit any specified vertex between the
given entry and exit. We can arrange arbitrarily long stays at any
cyclic component in the list.

## Sufficiency

The high end of any path forces $H=p$ by 1. A path with two low
ends and a mark has both ends periodic by 2. This proves that
$M\cap[a,b]$ is countable. We must still prove infinitude.

Use 3 and hold a marked vertex fixed. Choose one intermediate
cyclic component $B$. Fix all connectors and other repetition
counts. Insert $n$ full turns of $B$ between the two fixed parts,
starting with a path long enough to include the mark if it belongs
to $B$. These are distinct paths since the entrance to and exit
from $B$ are genuine changes of component. All their values are
strictly above $a$ and bounded away from $a,b$, by the marks and
the compactness of $Y$.

If $B$ is high, these values converge to $p$. None equals $p$.
In fact a path with the two low ends would then attain $p$ at
a finite site, so its two eventually periodic arms would force
it to be periodic by the trace calculation below. A path visiting
three distinct cyclic components cannot be periodic in an overlap
graph. Thus there are infinitely many values.

If $B$ is low, only finitely many sites, counted at fixed offsets
from one of the junctions, can exceed $a$ for large $n$. This follows
from the uniform cylinder estimate in long stretches of $B$ and
in both outer periodic ends. For each of these sites, one exterior
arm is fixed and the other is an injective function of $n$. On
the varying side the vertex path changes, since the exit from
the repeated cycle changes position. If the half-infinite digits
were unchanged, the entire digit word with the fixed opposite side
would be unchanged and the vertex path would be the same.
Thus each possible maximum occurs for only finitely many $n$.
This again proves infinitude.

An infinite compact countable set has a nonempty compact countable
derived set. The latter has an isolated point, since a nonempty
perfect subset of the line is uncountable (one can recursively
choose disjoint nested pairs of closed intervals). There are
gaps about $a,b$, so this is an isolated point of $M'$ in $I$.

## The periodic issue in the converse

We use an elementary consequence of the
[quadratic arm comparison](../2026-12-28-conjugates/README.md#1-a-comparison-for-a-single-quadratic-arm).
If a word with both arms eventually periodic satisfies $h_0=H=t$,
then its normalized algebraic trace is
$$
             t-\tfrac12\big((x-x')+(y-y')\big),
$$
where $x,y$ are the two arms and primes here denote quadratic
conjugation. Each difference is at most $t$, with equality
forcing the entire bilateral word to be periodic. For instance,
if $x'<-1$, $1/x$ is reduced, so that the left arm is purely
periodic immediately. Its bilateral periodic continuation has
height $x-x'$ at the corresponding phase. This is a limit of
heights of the given word. Equality gives $-x'=w_0+y$ and forces
the matching right arm as well. If $x'\ge-1$ the inequality is
strict since $w_0\ge1$. For a periodic height at the maximizing
phase, the two fixed points of the period matrix are $w_0+y$
and $-x$. Hence $t$ is irrational with rational square and its
normalized trace is zero. It follows that **any** centered witness
with two eventually periodic arms at such a value is periodic.

Suppose now $t\in L$ has a neighborhood in which $M$ is countable.
Choose a graph with thresholds as in (1) inside the neighborhood,
with $t\in(a,b)$. Shrink to exclude every other value of $L$ by
the finiteness in (1), choosing $b$ outside $M$ again. Every high
cyclic component is simple and has maximum $t$, and there is
at least one because of the one-sided realization of $t$.

**All** centered witnesses for $t$ are periodic. For a witness
with two simple ends this follows from the preceding comparison.
If one end is branching, let $C,D$ be its two end components.
By (1), $p_{CD}\le t$. The witness therefore maximizes at its
central vertex in the compact graph between $C$ and $D$. Both
arms must individually maximize there. Each is eventually periodic
by the finite greedy rule, so the same comparison applies.

Finally this implies an open gap immediately above $t$ in $M$.
Here is a direct argument valid for all digit sizes. Otherwise take
centered words of distinct values tending to $t$ from above.
A subsequence tends to a periodic centered word of maximum $t$.
Take a fixed even multiple $m>0$ of its period. The two heights
at $\pm m$ equal $t$ on that word. Write $X,Y$ for the changes
of the two fractional arms at zero in a nearby word agreeing on
a large middle block. At $+m$ the change in the arm going right
has the same sign as $Y$ and strictly greater magnitude if $Y\ne0$,
since the block from 1 to $m$ contracts with positive orientation.
The change going left has the sign of $X$ and strictly smaller
magnitude if $X\ne0$. Thus if $Y>0$ and $X+Y>0$ the height at
$+m$ exceeds the new central height when $X\le0$. If both
increments are positive, choose $m$ large enough that both
prefix maps contract by a factor below $1/3$. For $Y\ge X$
the increase at $+m$ exceeds $X+Y$. The reflected argument at
$-m$ deals with the cases in which $X>0$ is the larger increment.
This contradicts maximality at zero.

## Necessity and a stronger local statement

In fact **every point of a locally countable part of $M$**
has arbitrarily small windows $(a,b)$ about it satisfying all
requirements except possibly 3.

Take $t$ such a point. The countability test and the periodic
argument allow rational endpoints outside $M$ so close that
$L\cap(a,b)$ is empty or $\{t\}$. In the latter case choose $b$
in the gap just above $t$. This proves 1. To get the marks,
use $a\notin M$ and large centered blocks. The oscillation of
the central height on a vertex tends uniformly to zero. Mark when
its minimum exceeds $a$. A path with $H>a$ has a site exceeding
$a$ by a fixed positive margin by the gap about $a$. That site
will be marked, so compactness gives the required strict upper
bound on the graph avoiding the marks.

If a path with two low ends passes a mark and visits a branching
component, the mark cannot be in that component by (1). If the
component is later than the mark, keep the past up to it and
then stay in it forever. Keep the other low end unchanged.
The marked vertex remains, since splicing uses vertices and edges
of the overlap graph. This contradicts the second bound of (1)
for two low ends with one branching. The same argument in reverse
deals with a component earlier than the mark. This proves 2.
If there is no path as in 3, all values in the window except for
a possible $p$ come from paths between two simple cycles with
only acyclic vertices in between. There are only finitely many
such paths up to translation, including paths in just one cycle.
Hence $M$ is finite in this window.

In particular for $t\in M'\setminus M''$ the neighborhood may first
be taken disjoint from all other points of $M'$. Its intersection
with $M$ is countable, since all points other than $t$ there are
isolated in $M$. The smaller window is still infinite, so 3 holds.
This proves (2).

The equivalence is an effective search for a counterexample.
For example enumerate rational endpoints, radii for the overlap
tests and finite recodings, checking the inequalities exactly.
Every accepted input proves existence inside the prescribed open
interval. No bound on the inputs needed for a successful certificate
follows from this enumeration.
