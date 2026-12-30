# Low blocks and the one-sided approximation set

Use $A,R,S,J$ and (14)–(15) from [the target result](target.md).
Put $\epsilon=10^{-4}$. For a bilateral word of finite maximum
$v=H$, call a block **low on one parity** if throughout this
block either all even heights or all odd heights are at most
$v-\epsilon$. No condition is imposed on the other parity.
The block can be anywhere in the word.

## Two tests for R

For $t\in J$ the following are equivalent.

1. $t\in R$.
2. For every $\epsilon'>0$ and $N\ge1$ there is a bilateral word
   with $h_0=H\in(t-\epsilon',t+\epsilon')$ and a run of $N$
   consecutive 2s somewhere in the word.
3. In every open neighborhood of $t$ there are infinitely many
   **distinct** $v\in M$ such that for each $N$ some bilateral
   word with $H=v$ has a block of length $N$ low on one parity.

In 3 one may insist on one fixed word at each $v$ for all $N$.
Centering in 2 and keeping the value fixed across lengths in 3
are useful for different reasons. Below we give a quantitative
statement behind $3\Rightarrow1$.

Every member of $A$ is attained at a finite site and has arbitrarily
long 2 blocks, so 1 gives 2. It also gives 3, since by
[the target theorem](target.md) the local dimension of $R$ at
$t\in R\cap J$ is positive, $A$ is dense in $R$, and the heights
on the 2 end tend to $2\sqrt2$. We may restrict to heights above 4.

## Changing a long run

To prove $2\Rightarrow1$ take such centered representatives with
$v\to t$ and run lengths tending to infinity. Use $v>4$, so
the run is strictly to one side. Reverse if necessary to put
it on the right. At an **odd** distance from the center in
the middle of the run replace the 2 by 1 and put all 2s after
it. The new central height is strictly larger than $v$ by CF
order. Before the run all changes tend uniformly to zero because
the retained part of the run has length tending to infinity.
Inside and beyond the run all heights are below 4. Thus the
new maximum is at most $v+o(1)$ and strictly above $v$. The
unchanged left ray has limiting upper height at most $v$.

The left end can be made periodic. For each such change choose
$\delta>0$ smaller than one quarter of the gain at the center
and tending to zero. Far enough left every height is below
$v+\delta$. Fix a radius so that windows of this length in
each direction determine heights up to $\delta$ on the bounded
alphabet. The left tail in that region gives an infinite path
through overlapping windows each occurring in the region.
Close between two repetitions of the same window far out and
repeat that cycle toward the left. Every new far-left window
is one of the old windows, giving height at most $v+2\delta$,
including the limiting periodic maximum. All retained sites have
changed by at most $\delta$ by agreement through that radius
at the junction. The center still exceeds $v+2\delta$.
This gives words for $A$ approaching $t$.

## An exponentially small neighborhood of finitely many heights

Let $K\subset J\setminus R$ be compact. There are a finite
set $F$ of periodic maxima, constants $N_0,C$ and $\eta>0$
such that for **every** bilateral word with $v=H\in K$,
the existence of an $N$-block, $N\ge N_0$, on which one parity
stays at or below $v-\epsilon+\eta$ implies
$$
           f\le v\le f+C\,2^{-N/2}\quad\text{for some }f\in F.  \tag{16}
$$
The statement holds for all heights in an open neighborhood
of $K$ as well. The constants can depend on $K$.
The exceptional values may be taken of the form $\sqrt{\Delta}/q$
with $\Delta,q$ positive integers, by the periodic CF matrix formula.
In particular for each fixed $v\notin F$ in the neighborhood,
both parities in **every** sufficiently long block of **every**
representation exceed $v-\epsilon+\eta$ at some positions.

To prove (16) fix $t\in K$. Use (14) with $p_P<a<t<b$,
$U=(a,b)$ disjoint from $R$, $b-t<\epsilon/2$. We can use
the exact graph in [the parity argument](../2026-12-30-reflection/frequency.md#exact-finite-graphs-in-the-complement-of-m)
at the same time, with sufficiently large radius. Shrink the
height neighborhood to $a'<v<b'$ with $a<a'<t<b'<b$.
Choose $0<\eta<\min(\epsilon,b-b')$. It suffices to use finitely
many such neighborhoods by compactness.

In this graph every bilateral path avoiding $P$ and the isolated
exceptional cycles sees both parities above $b-\epsilon$ in
sufficiently long blocks, by the cited parity argument. In fact
there is $m$ such that a consecutive piece of $m$ vertices of
**any** bilateral path avoiding those vertices on the piece must
also see both such heights there. Otherwise shift the midpoints
of increasingly long counterexamples to zero, pass to a fixed
choice of the missing parity after shifting and take a limit.
It would be a bilateral counterexample with that parity everywhere
at most $b-\epsilon$, by continuity. An isolated exceptional
cycle can only occur as the whole word. Its two parity maxima
are both $v$ since its period is odd or has a tie across parities
for the exceptional words in that argument. Enlarge $m$ to
cover them.

A low block as in (16) therefore has a vertex of $P$ within
its first $m$ positions and one within its last $m$ positions.
For **any** site $j$ choose the farther of these two vertices,
at distance at least $(N-2m)/2$. Replace the part beyond it away
from $j$ by an infinite path in $P$, retaining that vertex. The
height at $j$ decreases by at most $C\,2^{-N/2}$, by uniform
continuity with the Fibonacci bound, absorbing $m$ into $C$.
This new path has ends $P,D$ or $D,P$ where $D$ is the
unchanged eventual component of the old word. For $D=P$
its maximum is below $a$. Otherwise by the failure of (15)
its maximum is at most $\max(a,s_D)$. Apply this argument along
sites with $h_j\to v$, keeping one order and one $D$ on a
subsequence. Once $C\,2^{-N/2}<a'-a$, the component $D$
must be simple and $p_D\ge v-C\,2^{-N/2}$. We also have
$p_D\le v$ from the original infinite end. This proves (16)
with the finite list of simple component heights. The use of
the error is important. A finite visit to $P$ need not allow
an exact replacement preserving a maximizing height.

For $t\notin R$ apply (16) with $K=\{t\}$ in its open
neighborhood. Taking $N\to\infty$ at a fixed $v$ in 3 forces
$v\in F$, contrary to infinitely many distinct choices.
This proves the remaining implication.

## Arbitrarily long low blocks on a single word

In the preceding neighborhood the centered words with
arbitrarily long such blocks on that one word form a finite
list. Indeed the two far apart visits force an eventual end
in $P$, because a path cannot return to a component once it
leaves it. Both ends cannot be in $P$ since $v>p_P$.
With the other component $D$ we have
$v\le p_{PD}\le \max(a,s_D)$ or the reverse-order version.
Thus $D$ is simple and $h_0=v=p_D=p_{PD}$ in the indicated
order. A centered maximizer of that graph between its two
ends has optimal arms at its central vertex. There are only
finitely many, with eventually periodic arms, as in
[the graph description](notation.md#finite-graphs).
This finiteness concerns centered representatives of fixed
words, in contrast to the varying words permitted in (16).
