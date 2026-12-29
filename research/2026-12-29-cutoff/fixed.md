# Sharp inverse-square control when one arm is fixed

Let $(a,b)$ be a gap of $M$, $4<a<c<b$ and
$$
               b\in V\setminus S
$$
in the notation of [the previous classification](../2026-12-28-bands/README.md).
Here $V$ includes $(4.082,4.127328)$, $(4.216371,4.52005]$
and the 14,526 recorded bands. The set $S$ consists of points
where the arm dimension varies in every neighborhood.
In particular, the hypothesis on $S$ holds if $b\notin L$.
We use the [notation and finite tests](ties.md).

## The result

For all large $Q$ one of the two following alternatives holds.

* We have $M[Q]\cap[c,b]=\{b\}$. This is equivalent to
  every centered witness at $b$ being periodic with an odd tie.
* For two positive constants independent of $Q$,
  $$
       [b-C_1/Q^2,b]\subset M[Q],\qquad
                M[Q]\cap[c,b]\subset[b-C_2/Q^2,b].              \tag{14a}
  $$

In particular if $b\notin L$, (14a) always holds. The upper
bound includes every separate accepted interval, even one
disconnected from $b$. In this case we will show a stronger
local assertion about the infinite graph itself.

## Passing to a fixed graph

Use the [one-arm argument](../2026-12-28-bands/local.md#one-free-arm)
at $b$ to take a sufficiently fine fixed graph $Y=A(u,k)$ with
$u>b$ and principal component $P$ at all twos. It has the
following properties.

1. Every vertex on a bilateral path either belongs to $P$,
   has no path from $P$, or has no path to $P$. In the latter
   two cases the entire past or respectively the entire future
   through that vertex is unique in $Y$ and eventually periodic.
   This uses the split lemma at **all** vertices.
2. For some $\zeta<b$, every occurrence with height $>\zeta$
   has vertex outside $P$. Use the central vertex with word
   on $[-k,k-1]$ about the site. This follows by fixing the
   smaller principal maximum first and then making the window
   long enough.
3. If $b\notin L$ take $u$ and the graph error so close to
   $b$ that every cycle has maximum $\le a$, as in
   [the transient case](transient.md). Increase $\zeta$ if
   needed, always keeping $a<\zeta<b$.

Every $t\in M[Q]\cap[c,b]$ tends uniformly to $b$. We can
extend the [two stopped arms](left.md#a-long-segment-from-any-finite-solution)
of any such finite solution to a word $w^*$ in $Y$, losing
only a bounded number of digits on each side. Indeed by taking
a fixed interior collar, the old heights are $\le u$ there.
This gives a finite path, and after deleting at most the number
of vertices at each end it extends bilaterally by repetition.
Consequently
$$
     |x^*-x|+|y^*-y|\ll Q^{-2},\qquad h_0^*=t+O(Q^{-2}),        \tag{14}
$$
where here $x$ is the **left** fractional tail and $y$ the
**right**, both read outwards, reversing the coordinate names of
(1). The superscript denotes the graph extension. The change
of names is convenient since by reflection we can always take
the left arm $x^*$ to be fixed by the central vertex, independent
of the future. There are just finitely many possibilities for
$x^*$ and the central digit $e$. Along any subsequence fixing
them we have
$$
             y^*\longrightarrow y_0=b-e-x^* .
$$
The limiting word $w^0$ is a genuine centered witness at $b$
by the growing tested segments. In particular the value of $y_0$
uniquely specifies the limiting right arm.

## The case in L

Here $b$ is isolated in $L$ since $S=L'$ on $V$.
Thus $b$ comes from a periodic word, by density of periodic
values in $L$. For the latter fact take two late occurrences
of one long centered window approaching a limsup and repeat
the intervening segment. All heights of the repetition are
bounded above by the late bound plus the window error, and
the repeated window gives the lower bound. In particular $b$
is an irrational square root of a rational. Every centered
witness has one quadratic arm by the graph argument, and
the other arm is $b$ minus a quadratic irrational and a digit.
It is algebraic of degree at most four. We justify the needed
quadraticity below.

If the fixed arm has limiting periodic maximum $b$, then $b$
belongs to the same quadratic field as that arm, since it is
a phase height of the arm period. Hence $y_0$ is quadratic.
If the other arm has limsup $b$, its eventual component cannot
be $P$. Every other recurrent component is a simple cycle by
the one-arm argument, giving quadraticity directly. If neither
limsup is $b$, both are at most $a$ because the limsups belong
to $L$. Thus there are only finitely many marked windows and
the [finite-marker theorem](../../theory/verified/right-end-finite-markers.md)
gives both arms eventually periodic. In every case the
[trace test](../2026-12-28-conjugates/README.md#2-trace-degree-and-periodicity)
now forces full periodicity, since $b$ has trace zero.

Take an even tie on the fixed left side of the limiting witness.
For $d=b-t$, the original finite test has increments $X=O(Q^{-2})$
on that fixed side and $Y=-d-X$ on the other. The denominator
of the chosen tie is fixed. Inequality (1) gives
$X\le\rho Y$ with $\rho$ bounded away from zero. Thus
$d\ll Q^{-2}$. This subsequence proof is uniform since there are
only finitely many choices of the limiting witness. The remaining
claims follow from [the finite tests](ties.md).

## The case outside L

All centered witnesses at $b$ have two eventually periodic arms
by the finite-marker theorem, with both endpoint cycle maxima
$\le a$. Every one of the finitely many fixed arm choices in $Y$
also has limiting periodic maximum at most $a$ by property 3.

There is a constant $J$ such that, in **any** bilateral path of
$Y$, a site with fixed left arm has all heights farther than $J$
to its left at most $\zeta$. Indeed that arm tends uniformly to
a low cycle. The same holds on the right. Call a site high if
its height is greater than $\zeta$. Thus if the origin is high
with fixed left arm, every high site $i>J$ has **no path to
$P$**, since a path to $P$ there would force its left arm to
be fixed. The high sites to the right of $J$ must therefore
lie within $J$ positions of each other. In a continuation that
eventually reaches and stays on the all-2 cycle there are no
high sites to the right of $J$ at all.

**Local assertion.** There are $J_1\ge J$ and $\epsilon>0$
such that every bilateral path in $Y$ with $h_0>b-\epsilon$
has $h_i\ge b$ for some $|i|\le J_1$.

Otherwise take paths with $h_0\to b$ from below and all
heights in a growing central window strictly below $b$.
Pass to a limit $w^0$ fixing the central vertex and the
orientation with fixed left arm. The limit is a centered
witness at $b$. Denote its right arm by $y_0$, those of the
approximants by $y'<y_0$. The lengths $n$ of common right
prefixes tend to infinity and are finite.

The right arm of the limiting word is eventually periodic.
Take a large $n$ and consider the cut after $n$ digits.
There are three paths with the same past through that cut.

1. The limiting word itself.
2. The approximating word, which takes a different next digit.
3. Follow the limiting period for an even positive multiple of
   its length and only then take the continuation in 2.

Path 3 is legal in $Y$ since for $n$ far into the periodic
part the entire vertex at the cut recurs. Here use the vertex
**ending** at the cut, so that its outgoing edge appends the
next digit. The extra period map is an increasing strict
contraction on the invariant fraction interval. It fixes the
limiting continuation. Hence the right fraction $y''$ of
path 3 satisfies
$$
                              y'<y''<y_0.
$$
This strict inequality is preserved between the appropriate
endpoints under any common prefix, even one that reverses order.

Use the [split lemma](../2026-12-28-bands/check.md#the-graph-argument)
on **2 and 3**. Its limiting separator gives a right fraction
in $[y',y'']$. At each retained site $|i|\le J$ the height
is a strictly monotone function of the varying exterior.
At path 2 it is strictly less than $b$, and at path 1 it
is at most $b$. Thus it is strictly below $b$ everywhere in
$[y',y'']$, regardless of its direction of monotonicity.
Using paths 1 and 2 directly would have allowed equality at
the wrong endpoint.

Take a sufficiently late padded version of the separator.
The split proof gives such paths **in $Y$** ending in all
twos, including when the separator equals one of its two
inputs. The strict bounds at the finitely many retained
sites persist, and $h_0$ is still $>\zeta$ since both input
fractions approach $y_0$. The uniform $J$ observation above
bounds every other height by $\zeta$. This puts a Markov
value strictly inside the gap. The contradiction proves the
local assertion.

Finally at each index $|i|\le J_1$, the height in the graph
extension from (14) is at most $t+O(Q^{-2})$ by the finite
bounds and the fixed number of removed digits at that index.
The central height tends to $b$, so the local assertion yields
$b-t\ll Q^{-2}$. The lower inclusion follows from (13) of
[the transient case](transient.md).
