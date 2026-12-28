# Exact approximation at and away from left endpoints

Use the notation and finite-graph construction of the [main note](README.md).
For irrational $\alpha\in(0,1)$ set
$$
 c(q,\alpha)=\frac1{q\lVert q\alpha\rVert},\quad
 \lambda(\alpha)=\limsup_{q\to\infty}c(q,\alpha),\quad
 E(t)=\{\alpha:\lambda(\alpha)=t,\ c(q,\alpha)\ge t\ \text{infinitely often}\}.
$$
Here $\lVert\cdot\rVert$ is distance to the nearest integer. Replacing
$\ge$ by $>$ leaves the conclusions about existence and cardinality
unchanged. A value is called admissible when $E(t)$ is nonempty.
For the earlier criterion by quadratic generators, see
[Gayfulin, Theorem 2](https://arxiv.org/pdf/1704.08060#page=3).

For finite $t\in L$ there are exactly three cases.

|Position of $t$|Size of $E(t)$|Additional conclusion|
|:--|:--|:--|
|Left endpoint, $t$ irrational with $t^2$ rational|Countably infinite|Every member is quadratic|
|Any other left endpoint|Zero|Every generator has divergent scaled deficit|
|Right accumulation point|Continuum|Any prescribed null excess is possible infinitely often|

In particular every irrational square root of a rational in $L$
is admissible. This last statement is about values **already in $L$**.

## 1. Left endpoints

Write $\alpha=[0;a_1,a_2,\ldots]$ and let $p_n/q_n$ be the $n$th
convergent. For all large $n$ the coefficient for $q_n$ is
$$
 c(q_n,\alpha)=a_{n+1}+[0;a_n,\ldots,a_1]+[0;a_{n+2},a_{n+3},\ldots].
$$
Suppose $\lambda(\alpha)=t$ is a left endpoint. Fix the component
eventually followed by this expansion, as in
[Section 3](README.md#3-which-endpoint-words-have-quadratic-arms).
For each possible central edge $e$ let $\xi_e$ be its maximal
backward fractional tail. These are finitely many eventually periodic,
irrational continued fractions. For every large $n$ the actual future
at $a_{n+1}$ can be used with $\xi_e$ for the actual edge $e$. Hence
$$
 t-c(q_n,\alpha)\ \ge\ \xi_e-[0;a_n,\ldots,a_1].
$$

There is a fixed $N$ such that the segment starting at $a_N$ follows
the component, and the past through $a_N$ can be continued farther
back within the component. Compare $a_n,\ldots,a_N$ with the digits
of $\xi_e$. Up to their first mismatch one knows the common CF
prefix. If there is a mismatch in this segment, it gives the smaller
side of the alternating order for the actual sequence, since a
bilateral extension in the component exists. This order also applies
with the true finite prefix as soon as the mismatch is away from
the initial end.

Now assume $\alpha$ is nonquadratic. For every fixed $J\ge N$,
there are only finitely many $n$ with $a_n,\ldots,a_J$ agreeing
in full with the corresponding beginning of $\xi_e$. Otherwise
pass to a constant $e$ and to a fixed length class modulo its period.
For each fixed $i\ge J$, the digit $a_i$ then agrees with the digit
at position $n+1-i$ in the periodic part of $\xi_e$ for all sufficiently
large indices of this subsequence. The resulting right-infinite word
starting at $J$ would itself be periodic. Thus for all large $n$ there
is a first mismatch $a_{j(n)}$ in the comparison and $j(n)\to\infty$.

All digits of this expansion and of the finite list of $\xi_e$ have
a common bound $A$. At the mismatch the two tails starting with
different digits have values separated by a positive constant depending
only on $A$. Indeed after the differing digits their residual fractional
tails are bounded away from 0 and 1, since they have at least two
further digits in the range $1,\ldots,A$. The single-digit images of
such a compact interval are disjoint. The derivative of the common
prefix $w=a_n\cdots a_{j+1}$ is at least $1/(4Q_w^2)$ in absolute
value on $[0,1]$, where $Q$ is the continuant. We obtain
$$
 t-c(q_n,\alpha)\ge \frac{c_A}{Q_w^2},
 \qquad q_n\ge Q_w q_j .
$$
The second inequality uses the product of the two CF matrices
and invariance of the continuant under reversal. This proves
$q_n^2(t-c(q_n,\alpha))\to+\infty$.

For the remaining denominators, take the nearest numerator $p$ and
reduce $p/q$ to $p'/q'$, with $q=kq'$. If the reduced rational is
not a convergent, Legendre's criterion gives $c(q,\alpha)\le2$.
If it is a convergent and $k\ge2$, its coefficient is divided by
$k^2$. For large $q'$ the result is at most $(t+1)/4$. For bounded
$q'$ the coefficient tends to zero as $q\to\infty$ along these
multiples. Since $t\ge\sqrt5$, we have proved
$$
 \boxed{\lim_{q\to\infty}q^2\big(t-c(q,\alpha)\big)=+\infty}
 \qquad(\alpha\ \text{nonquadratic}).
$$

A quadratic irrational always gives a periodic limiting word and
a constant that is irrational with rational square. Conversely
if $t$ is a left endpoint with those arithmetic properties, take
any expansion of constant $t$ and a centered limit realizing its
limsup. By the [conjugate comparison](README.md) this limit is
periodic. Use its digits from a phase chosen so that a maximum
occurs after an odd number $n$ of initial digits infinitely often.
Such a phase exists for even periods as well as odd periods. The
truncation $[0;a_n,\ldots,a_1]$ then strictly exceeds the periodic
infinite backward value, since a composition of $n$ decreasing maps
is decreasing for odd $n$. This constructs a quadratic member of $E(t)$.

There are infinitely many distinct such members. For example,
put two additional digits in front of this periodic expansion,
with the second digit so large that the new backward fractional
value at the cut is less than the infinite periodic past there.
The first digit can vary freely. The same odd lengths in the
periodic part still give strict excess, and the limsup is unchanged.
Quadratic irrationals are countable. This proves the first two rows.

## 2. Right accumulation points

Let $t\in L$ be approached from above by points of $L$ and let
$\rho:\mathbb N\to(0,\infty)$ tend to zero, with no monotonicity
assumption. We construct continuum many $\alpha$ with
$\lambda(\alpha)=t$ and $c(q,\alpha)>t+\rho(q)$ infinitely often.

First, there are periodic words with distinct maxima decreasing to
$t$ from above. To approximate any $v\in L$, take an expansion
with that limsup. Far along it every height is below $v+\epsilon$
and infinitely many exceed $v-\epsilon$. The digits there are
bounded. Take an arbitrarily long centered window recurring at
these latter positions. Cut at two well separated occurrences.
Repeating the segment between the cuts preserves all windows up
to a radius tending to infinity with that window length, including
one at the cut. Thus its periodic maximum is within $2\epsilon$ of
$v$ for a sufficient radius. Apply this with errors smaller than
half the distance of $v$ to $t$, then take a decreasing subsequence.

All selected periodic words use a common finite alphabet. Choose a
phase in each and pass to a convergent subsequence in the bilateral
shift. At stage $j$ choose two of the remaining phased words, of
different maxima in $(t,t+1/j)$, each agreeing with the limit on
$[-j,j]$ at the chosen phase. The two choices can be made in advance
for each stage. In an output expansion concatenate integral numbers
of periods starting at their chosen phases, choosing either word
independently at each stage.

Choose the repetition counts so that the two candidate blocks at
stage $j$ have the same length, at least $4j$, and already differ
within it. The phased infinite repetitions must differ because
the maxima differ. Make the blocks longer if necessary. In the
interior of each there is a position with height within one third
of the excess of its periodic maximum over $t$, for every past and
future. This follows by taking a long enough periodic window about
a maximizing phase. The position may also be taken so late that
$\rho(q_n)$ is below one third of that excess, since denominators
grow at least as fast as Fibonacci numbers. This proves the required
infinitely many strict inequalities.

For every fixed radius, all sufficiently late windows about seams
agree with windows of one of the adjacent periodic words, by the
common phase condition. Other late windows already do. The uniform
CF error therefore gives $\limsup c(q_n,\alpha)\le t$, and the
convergent formula for the Lagrange constant gives equality. Distinct
binary choices produce distinct expansions. Only countably many
are quadratic. This proves the last row.

## 3. A reformulation on the open side of the Berstein problem

For a closed interval $[l,h]$ with $l,h\in L$, inclusion in $L$
is equivalent to every $t\in L\cap[l,h)$ admitting **one nonquadratic**
member of $E(t)$. One direction uses Section 2. For the other, a
missing point would lie in a component of the complement with left
endpoint in $L\cap[l,h)$, contradicting Section 1. It is enough to
test those $t$ expressible as an integer plus two quadratic
irrationals with nonnegative normalized trace, by the main note.
The verified inclusion and rational witnesses supply the two ends
of the Berstein interval. This reduction leaves the universal
existence assertion open.

## 4. Sharpness, and the isolated case

At a nonisolated left endpoint $t$ and for **every** function
$\Psi(q)\to+\infty$, continuum many nonquadratic expansions of
constant $t$ satisfy
$$
 0<q^2(t-c(q,\alpha))<\Psi(q)
 \quad\text{for infinitely many }q.
$$
Thus the divergence in Section 1 has no uniform divergent rate.
At an isolated $t$ all expansions of constant $t$ are quadratic.

Indeed, work with the finite graph for the right-hand gap at $t$.
Every constant approaching $t$ strictly from below supplies a
centered realization in a component of this same graph by taking
a limit of centered windows at near peaks. Taking a subsequence
with fixed component, we get a component $C$ with maximum $t$
that also supplies infinitely many distinct smaller maxima.
It cannot be a simple cycle.

Conversely, if a component with maximum $t$ is not a simple cycle,
choose a centered maximizing path $u$ in it, and a vertex with two
different outgoing edges in the component. Close both choices
to walks at that vertex, then repeat them up to a common length.
This gives two possible codes of the same length distinguished
by their first edges. From the vertex one can follow either code,
walk to the beginning of any fixed finite segment of $u$, traverse
it, and return to the vertex. Periodic repetitions with arbitrarily
long centered segments of $u$ have maxima arbitrarily close to $t$.
For each fixed segment there are infinitely many distinct periodic
digit sequences of this form by allowing arbitrary finite strings
of codes before the segment. To see infinitude, for every $m$
the $2^m$ choices of a string of $m$ codes are distinguished on
the first $m$ code lengths as edge paths. Distinct bilateral paths
are distinguished by the full digit sequence in this overlap graph.
Only finitely many of these periodic sequences can have maximum $t$,
even allowing shifts, since their centered maximizing words are
finite in number and each has finite period. Thus $t$ is accumulated
from below. This proves the isolated case, since an expansion of
constant $t$ eventually follows one component of maximum $t$.

Use the same vertex and two codes in $C$ for the nonisolated case.
At each stage choose a code, then follow a path of bounded length
to the start of a segment of $u$ with $m$ digits to the left of
its central maximum. From the finite past before this stage one
can bound the denominator just before the segment by some $B$,
independently of $m$ and of which code is chosen. Take $m$ so
large that $\Psi(q)>4B^2+1$ for every possible denominator $q=q_n$
immediately before the central digit. This is possible by Fibonacci
growth. Let $Q$ denote the continuant of those $m$ digits.
The error from truncating or replacing the left half is at most
$Q^{-2}$ and $q\le2BQ$. Follow the right side of the segment so
far that its remaining uncertainty is at most $1/q^2$. Return to
the vertex and continue. In particular,
$$
 q^2\lvert t-c(q,\alpha)\rvert\le 4B^2+1
$$
at these selected convergents. We may take the lengths $m$
strictly increasing. The whole expansion follows $C$, so its
limsup cannot exceed $t$ by uniform contraction. The selected
heights tend to $t$ by the left and right error estimates.
The binary choices give continuum many different expansions.
Here the initial vertex and the finite past specify a forward
edge path uniquely from the full label sequence, since the new
digit on each step is eventually a center label. Omit the countably
many quadratic expansions and apply Section 1 to obtain the strict
lower sign eventually.
