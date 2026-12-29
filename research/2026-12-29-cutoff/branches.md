# An exact description of the accumulation set on the classified ranges

This part is independent of any assumed gap. Fix
$t_0\in V\setminus S$, with [the ranges $V$ and the variation
set $S$](../2026-12-28-bands/README.md), and let $d=d(t_0)$
be the arm dimension. Primes denote accumulation sets.
There exists an open interval $O$ about $t_0$ on which the
following description holds.

* $M'$ is obtained, after restriction to $O$, by taking a finite
  union of images of the tail sets of a **single strongly connected
  digit graph** of dimension $d$. Each map is the maximum of
  finitely many fractional-linear functions of nonzero derivative
  on its domain. The union may be empty.
* $M'$ carries a locally Ahlfors $d$-regular measure there.
  The entire $M$, including the isolated points, is locally
  contained in a finite union of sets with Assouad dimension
  at most $d$, with the power $d$ itself allowed in the covering
  bound. In particular at any point of $M'$ in this neighborhood
  the local Hausdorff, packing, lower and upper box, and Assouad
  dimensions of $M'$ and $M$ all equal $d$.
* Except at a finite set of values in $O$, each member of
  $M'\cap O$ has a centered witness with a unique peak and
  a positive margin to all other sites. An isolated point
  of $L$ belonging to $M'$ here would entail a bounded-digit
  quartic irrational of a specific form, as described below.

Here locally Ahlfors regular means uniform upper and lower
measure bounds by constants times $r^d$ on balls of small
radius $r$ centered on the set in any compact subinterval.
It makes no assertion about the mass of an isolated point of $M$.

## The directed graph

Use the [fixed graph argument](fixed.md#passing-to-a-fixed-graph)
at $t_0$, now without a gap. Recall the inputs from
[the one-arm theorem](../2026-12-28-bands/local.md#one-free-arm).
There is a graph $Y=A(u,k)$ with $u>t_0$, containing all
bilateral words of height up to $u$, whose principal component
$P$ at all twos has maximum strictly below $t_0$. Every central
vertex of a sufficiently high site is outside $P$. If there
is no path to that vertex from $P$, its entire past is unique.
If there is no path from it to $P$, its entire future is
unique. Work only with vertices occurring in bilateral paths.
Every other recurrent component is a simple cycle. The graph
is invariant under reversal in the sense of paths with reversed
vertex words, with $P$ mapped to itself.

We can use constants $\zeta<t_0$ and $O\subset(\zeta,u)$ such
that sites above $\zeta$ are outside $P$, the maximum of $P$
is below $\zeta$, and **each cycle outside $P$ has maximum at
most $\zeta$ or equal to $t_0$**. Indeed $S=L'$ on $V$,
so $t_0$ is not an accumulation point of $L$. Take the graph
with $u$ and its exterior error close enough to $t_0$ to exclude
cycle heights above $t_0$, and increase $\zeta$ towards $t_0$
if needed. The dimension at every vertex of $P$ is $d$ by
[the same theorem](../2026-12-28-bands/local.md#one-free-arm).
Here use the digit appended to the vertex, rather than the
center label, for the tail. This just shifts by $k$ positions.

Call a vertex outside $P$ a source vertex if it has no path
from $P$. This includes any predecessors of it. Any source
vertex has a unique past, which is eventually periodic. A
vertex outside $P$ which is not a source vertex has no path
to $P$. The dual description holds on reversing the word.

## Moving from a source to the principal component

For each edge $e_0:v\to w$ with $v$ outside $P$ and $w$ in
$P$, use the unique past through $v$, take that edge, and
stay in $P$ from $w$ onward. Denote by $K_w$ the set of
outgoing tails from $w$ in $P$. The vertex $v$ is necessarily
a source vertex. Thus the whole word is determined by one
fraction $z\in K_w$. The height supremum on it is denoted
$H_{e_0}(z)$.

The sites with central vertices in $P$ stay below $\zeta$.
Far back on the left the heights converge, phase by phase, to
a fixed periodic cycle maximum and its other phase heights.
This is uniform in $z$. At any fixed site on the left, the
height is a fractional-linear function of $z$ with nonvanishing
derivative, since all digits up to the cut and the entire
backwards direction are fixed. These functions are smooth
on a common interval containing $K_w$.

If the left cycle has maximum $\le\zeta$, shrink $O$ to have
lower endpoint strictly above $\zeta$. For membership in $O$
we need only a fixed finite set of sites on the left.
Take the maximum $f_{e_0}$ of their height functions,
including at least one site. This maximum agrees with
$H_{e_0}$ whenever either value is in $O$. For two distinct
sites equality of heights can occur for at most one $z$.
Indeed by the two-center identity in
[the tie computation](../2026-12-28-conjugates/ties.md#1-rational-ties-in-arbitrary-markov-words),
one exterior is fixed and the other is a strictly monotone
fractional-linear function of $z$. The identity uses just the
equality, with no rationality assumption. Thus the maximum has
finitely many smooth monotone pieces.

If the left cycle has maximum $t_0$, the only possible
value of $H_{e_0}$ sufficiently close to $t_0$ is $t_0$ itself.
To see this, first reduce the supremum on the periodic part
of the past to the maximum of $t_0$ and a fixed finite list
of sites. Use a doubled period. At successive repetitions
going into the past, one arm is fixed at the periodic value
of that phase and the other is iterated by the same strictly
increasing contraction. Its values lie between the first
one and the periodic limit. Add the finite nonperiodic part.
If $H_{e_0}>t_0$ could approach $t_0$, a limit by compactness
would have an attained maximum $t_0$ at one of those fixed
sites. This is impossible. The periodic maximum $t_0$ is
an irrational square root of a rational, and the periodic arm
belongs to the same quadratic field. Thus both arms at the
attainment would be quadratic, forcing full periodicity by the
[trace test](../2026-12-28-conjugates/README.md#2-trace-degree-and-periodicity).
A periodic path cannot pass from outside $P$ into $P$.
There are finitely many edges, so use a common smaller $O$.

## Both inclusions

We claim that
$$
        M'\cap O=O\cap\bigcup_{e_0} f_{e_0}(K_w),                 \tag{15}
$$
using only the edges above whose left cycle has maximum
$\le\zeta$. Each listed image in $O$ consists of Markov values.
Every point in it is an accumulation point since the tail set
is perfect and the function is continuous and finite-to-one.
There are finitely many ties. At any other value in $O$ the
maximizer on such a word is unique and the other sites have
a uniform margin for that word.

Conversely fix $t\in M'\cap O$, and take a sequence of different
values $t_i\in M\cap O$ tending to it, all different from $t_0$.
Center at a maximum, reflect as needed and pass to a subsequence
fixing a source vertex at zero and its unique past. Take a
bilateral limit at height $t$. Every vertex in its future
can reach $P$. Otherwise the entire continuation from that
vertex is unique. All late members of the sequence would agree
in both directions, which is impossible.

The limit must enter $P$ at a finite position. If it did not,
every future vertex would be a source vertex. Infinitely many
visits to a repeated vertex with unique past force the whole
word to be periodic. Indeed use the backwards cycle of that
vertex, which determines its entire past, and let the visit
position tend to infinity. The limit is then a periodic
witness with maximum $t=t_0$. The original words have this
identical infinite past, so their maxima $t_i$ cannot be
smaller than $t_0$. Nor can a strictly larger maximum be at
zero. At a fixed even multiple of the period to the right,
within the common part for late $i$, the same phase has
strictly higher height. In fact the right fraction at zero
is an increasing strict contraction of the right fraction
at that later phase, with fixed point the periodic value,
and the left fractions agree. This rules out the periodic
limit.

After first entering $P$ the limiting path stays there since
it can always return. Its crossing is one of the edges under
consideration, and its left cycle cannot have maximum $t_0$.
In the latter case a centered maximum in $O$ would be $t_0$
and would contradict the trace test as above. This proves (15).

## Dimensions and the arithmetic consequence

Use the Ahlfors $d$-regular measures on $K_w$ as in the
[cylinder calculation](../2026-12-29-diagonal/operator.md#graphs-and-measures).
The 2-loop and strong connectivity give primitivity. Push
each measure forward by $f_{e_0}$ and add them. The lower
ball bound follows from a global Lipschitz constant on each
domain. For the upper bound the preimage of an interval is
contained in finitely many intervals of comparable or smaller
length, using the inverse derivatives of the finitely many
individual height functions. This proves local regularity
on $M'$.

For all of $M\cap O$, center a witness at a high vertex and
choose the orientation with fixed left arm. The value therefore
belongs to one of finitely many translates of future sets of $Y$.
The latter have the uniform local covering bound
$$
               N_r(E\cap I_R)\ll (R/r)^d,\qquad 0<r\le R\le1    \tag{16}
$$
for any interval of length $R$. Here $N_r$ counts intervals of
length $r$. To verify it, from each vertex the number of paths
of scale comparable to $\rho$ is $O(\rho^{-d})$. Decompose
into successive strongly connected components and individual
transition edges. Outside $P$ each component is a singleton
or a simple cycle. A path has a bounded number of transitions
and at most one segment in $P$. The sum of $\ell^d$ over
possible parts outside $P$ is finite by geometric decay on
each repeated cycle. With no visit to $P$ this already gives
the count. With a visit fix the two exterior parts, apply
the cylinder bound inside $P$ at scale comparable to $\rho$
divided by their scale product, and sum. Bounded distortion
costs only a fixed factor here. Stop now at scale $R$, using
separation to obtain only boundedly many prefixes meeting
$I_R$, then use that count at scale $r/R$ on their continuations.
Fixed vertex digits do not affect the estimate. This proves
(16), hence the upper dimension statements, with the matching
lower bounds from (15).

An isolated point $t_0$ of $L$ here is the maximum of a periodic
word, so $t_0^2$ is rational and $t_0$ irrational. If also
$t_0\in M'$, (15) gives a nonperiodic centered word at $t_0$
with one quadratic fraction $x$ and the other
$$
                            y=t_0-e-x .
$$
Here $e$ is the digit at the maximum. The fields
$\mathbb Q(t_0)$ and $\mathbb Q(x)$ must differ, by the
trace test. The four independent conjugations then give
four different values of $y$, since a nonzero rational
multiple of a quadratic square root in one field cannot
lie in the other. Thus $y$ has degree **exactly four**,
all its partial quotients are at most three, and its arm
eventually stays in $P$. There is no second maximum on
this witness. Such a tie would make the variable arm
quadratic by the same two-center identity. In particular,
$t_0$ is not merely an accumulation point from one side.
A one-sided gap of $M$ at $t_0$ would force both arms to
be quadratic by either the left endpoint or the finite-marker
theorem, since both tail limsups on this witness are strictly
less than $t_0$.

This implication gives no example of a quartic irrational
with bounded partial quotients. It identifies a necessary
condition for this kind of accumulation.
