# Detecting the support by the component of 2

We prove the [dimension and support statements](README.md).
Use the [graphs and interpolation estimates](interpolation.md).
In this file all one-sided digit sets are evaluated by taking their
fractional continued fractions.

## 1. Dimension facts

For a closed shift-invariant set $Y$ on a finite alphabet, its
one-sided projection has Hausdorff dimension equal to the abscissa
of exponential decay of
$$
 Z_m(Y,s)=\sum_{w\in\mathcal W_m(Y)} Q(w)^{-2s}
$$
over its length-$m$ words. The same dimension is its upper box
dimension. Here are details. The sums are submultiplicative. If
one of them is strictly less than 1 the sequence decays exponentially.
This gives Hausdorff upper bounds by cylinders and the box bound by
stopping when $Q^{-2}$ first passes below the desired scale. At
that stop $Q^{-2}$ is also bounded below by a constant times the
scale, and the sum over stopping words is bounded by the sum
over all lengths. Conversely, for $s$ larger than the Hausdorff
dimension, cover the projection by finitely many cylinders of
positive lengths with sum of $Q^{-2s}$ less than 1. This is
possible since small intervals can be replaced by boundedly many
cylinders stopped at their length scale, and these cylinders are
relatively open on the bounded-digit set. Concatenate from the cover
until fewer digits than the maximum cover length remain, using
shift invariance. The resulting geometric series, multiplied by
the finite sum of terminal weights, bounds $\sum_m Z_m(Y,s)$.
This proves the criterion.

For a decreasing sequence of nonempty such sets on a common
alphabet, each fixed finite language eventually agrees with
that of their intersection by compactness. The criterion by a
strict inequality at a single length shows that their dimensions
converge to that of the intersection. In particular $d$ is
right-continuous in our range. Also, for any finite graph as
above, the dimension of all path projections is the largest
component dimension, since a one-sided path eventually stays
in one strongly connected component. For a single component
its projection dimension equals the loop count exponent in
[the rate proof](../2026-12-28-conjugates/rates.md#1-counting-words-by-continuant).
The upper estimate there uses all path words. For the reverse
estimate, concatenate all independent choices of common-length
loops with $R=\log Q$ between $r$ and $r+1$, of number
$\exp((2d_C+o(1))r)$ as $r\to\infty$ along the chosen scales.
The log continuant after $j$ loops is at most $j(r+1+\log 2)$.
The product mass and stopping argument gives dimension at least
the log of the number of choices divided by $2(r+1+\log 2)$.
The exponent is unchanged on reversing paths.

We also need strict dimension drop when a word is removed from
a positive-dimensional strongly connected component. Choose a
fixed path in the component spelling the word. For sufficiently
large fixed $p$, any two vertices joined by a path of length $p$
can be joined in that length through the fixed path. Indeed the
closed walk lengths at a base vertex generate all sufficiently
large multiples of their gcd, by using finitely many of the
lengths with the same gcd. For each pair of vertices use a
fixed walk through the base and the prescribed path. All walks
between that pair have the same length modulo the gcd, by closing
them and including a route to and from the base. There are only
finitely many vertex pairs.

Weight paths of length $n$ by $Q^{-2s}$ with $s$ the component
dimension. Conditional on the rest of the path and the end
vertices of an internal block of length $p$, there is a uniform
positive probability of seeing the prescribed path inside it.
There are finitely many block choices. The two joins affect the
product of continuants by a factor at most 4, uniformly in the
outside pieces. Apply this estimate to disjoint interior blocks,
conditioning on the others each time. Avoiding the word costs
an exponentially small factor in $n$. The original total weight
is $\exp(o(n))$ at $s$, by submultiplicativity, the criterion
above and exponential upper and lower bounds for $Q$. Endpoint
vertex multiplicity for any fixed digit word is bounded by a
constant of this graph. Thus the surviving language has
exponentially decaying sums at $s$ and still does so slightly
below $s$. This proves strict drop.

## 2. Principal heights

Fix $t\in I$. Take thresholds $u_j\downarrow t$ strictly above
$t$ and radii $k_j\uparrow\infty$, satisfying the restrictions in
the [graph proof](interpolation.md). Write $Y_j$ for the bilateral
path shift and $P_j$ for the principal component shift, and put
$$
 m_j=\max\{h_0(x):x\in P_j\}.
$$
The shifts $Y_j$ decrease to $X_t$. The longer central windows
project to shorter allowed windows, since a completion for the
former gives a completion for the latter. In particular the
principal components are nested as shifts. A path within such
a component can be connected before and after any finite part
to the constant 2 cycle, which remains there on projection.
Hence $m_j$ decreases to some $m\le t$. Since the other components
have dimension at most $4/25$ and the principal one has dimension
strictly above $11/20$, we have
$$
 \dim_H P_j^+=\dim_H Y_j^+\downarrow d(t)>11/20,
$$
where the superscript $+$ denotes the one-sided CF projection.
The strict lower bound in the limit uses the same fixed language
avoiding 13 and 31 at every stage including $X_t$.

If $m<t$, choose a graph with $m_j<t$. For $m_j<v<u_j$,
the shift $X_v$ contains $P_j$ and lies in $Y_j$. Thus $d(v)$
is constant on that interval. Conversely suppose $m=t$ and
choose a sufficiently small $\epsilon>0$. Take $j$ so large
that $Y_j\subset X_{t+\epsilon}$. A path in $P_j$ with height
at least $t$ at a specified site gives a finite word forbidden
throughout $X_{t-\epsilon}$, by uniform continuity. Paths of
$X_{t-\epsilon}$ eventually remaining in the principal component
avoid that word. By strict drop their projections have dimension
strictly below $\dim_H P_j^+$. All other projections have
dimension at most $4/25$. Therefore
$$
 d(t-\epsilon)<\dim_H P_j^+\le d(t+\epsilon).
$$
We have proved $m=t$ exactly when $t\in S$.

This is equivalent to the following statement. For every
$\epsilon>0$ and $N\ge1$ there is a periodic word with maximum
within $\epsilon$ of $t$ containing $2^N$. Indeed for $m=t$
close an arbitrarily long peak window in a sufficiently late
principal component through the all-2 cycle, waiting there
arbitrarily long. The whole path is in $Y_j$. In the other
direction, fix a graph and take these periodic words with
$N\ge2k_j$ and $\epsilon\to0$. Their maxima are eventually below
$u_j$ so they are paths of $Y_j$, and the long 2 run places
their entire periodic paths in $P_j$. Thus $m_j\ge t$ for
each $j$.

## 3. Exact level dimensions

Every one-sided sequence with Lagrange constant $v<u_j$ eventually
follows $Y_j$. Its digits are eventually in the alphabet, and all
sufficiently late coefficients are bounded above strictly below
$u_j$. The difference made by completing the finite past to a
bounded infinite past tends to zero. The CF convergent formula
then gives the assertion. If $m<t$, such a sequence of constant
$t$ eventually follows a nonprincipal component of the chosen
graph, since staying in $P_j$ would give limsup at most $m_j<t$.
Thus $\dim_P G(t)\le4/25$. In general the same argument without
discarding the principal component gives $\dim_P G(t)\le d(t)$
by letting $j$ grow.

If $m=t$, we construct a set of dimension $d(t)$ with constant
$t$. At each stage $j$ use loops at the all-2 vertex in $P_j$.
Choose a common edge length and a log continuant interval
$[r_j,r_j+1)$ with $r_j\to\infty$ so that the log number of loops
is at least $2(d(t)-o(1))r_j$, as justified in Section 1.
Also prescribe one loop at this vertex with a sufficiently long
centered peak segment to ensure a coefficient greater than
$t-1/j$ for every exterior. Such a segment exists since $m_j\ge t$.
Each stage consists of many arbitrary choices of the first loops,
the prescribed loop and a run of 2s at least $4(k_j+k_{j+1})$ long.
We concatenate the **center labels**. One may include the same
padding before the first stage.

For any fixed $j$, all stages from $j$ onwards follow $Y_j$
even across their seams. Each individual loop based at the all-2
vertex is legal in its own graph with infinite 2 padding, and
the runs are long enough that a radius-$k_j$ window sees only
one side of any change of graph. Therefore the limsup is at most
$u_j+e_{k_j}$ for each $j$. The marked coefficients ensure equality
to $t$ in the limit.

For completeness take all the scales, connecting paths and
prescribed loop lengths first. Choose repetition counts $N_j$
so that $N_jr_j$ dominates, by a factor tending to infinity,
the preceding total maximum log continuant, the cost in log
continuant of the prescribed part and padding at stage $j$,
and $r_{j+1}$. These conditions can be imposed successively.
The product probability uniform on each free choice has
negative log cylinder mass at least $(2d(t)-o(1))F$ where $F$
is the sum of $r_i$ over completed free loops. The log continuant
of any prefix is at most $(1+o(1))F$. The loss per loop is at
most $1+\log 2$, the one incomplete loop costs at most
$r_j+O(1)$ and prescribed blocks have negligible cost by the
growth conditions. The stopping estimate of the
[rate construction](../2026-12-28-conjugates/rates.md#3-a-variable-block-construction)
proves the Hausdorff lower bound. Thus $t\in L$, and it is
also in $M$ by taking a centered limit at the marked coefficients.

## 4. The exceptional height sets

For each $t\notin S$ in $I$ choose a graph as above with $m_j<t$.
Use a small open interval $J$ about $t$ in $(m_j,u_j)\cap I$.
For every $v\in J\cap L$, choose an expansion of constant $v$.
It eventually follows one nonprincipal component, so a limit
at the peaks gives a centered maximum with both arms from that
same component. Its two one-sided projections have upper box
dimension at most $4/25$ each. A Lipschitz sum on their Cartesian
product and the finite choice of central digit and component
give upper box dimension at most $8/25$ for $L\cap J$.

For $v\in J\cap M$, take a centered realizing word by compactness.
Its two ends eventually stay in components of $Y_j$, possibly
different ones. They cannot both be principal since then the
entire intervening path would be principal as well. After
fixing the finite middle and both components, the dimension
bound is $4/25+18/25=22/25$ by the same product argument and
[the absolute bound](interpolation.md#5-two-absolute-pressure-bounds).
There are countably many such choices. Use a countable subcover
by intervals $J$ and countable stability of packing dimension.
This proves the two exceptional-set estimates.

On the restricted ranges of Section 3 of the graph proof choose
the thresholds and radii there. Then every nonprincipal recurrent
component is a simple cycle. Thus $J\cap L$ is finite and every
one of its points is isolated. For $M$ the zero-dimensional arm
reduces the other bound to the dimension of $Y_j^+$, equal to
$d(t)$ by the squeeze in Section 2. Finally, $S$ has no isolated
point on these ranges. One direct argument is to use the principal
loops through arbitrarily long runs of 2. If $t\in S$ were isolated
in $L$, take $j$ so large that the spectrum of periodic maxima
of $P_j$ near $t$ can only contain $t$. Repeating a sufficiently
long near-peak segment with arbitrarily many intervening choices
in this nonsimple component gives infinitely many distinct periodic
paths, all with maximum $t$. At a left endpoint of $L$ only
finitely many centered periodic words can have that maximum,
as [proved by the finite graph argument](../2026-12-28-conjugates/README.md#3-which-endpoint-words-have-quadratic-arms).
Their shifts give only finitely many periodic words, a contradiction.
Equivalently, use $\dim_H G(t)>0$ and the isolated case of the
approximation theorem. Since $L$ is closed, this proves $S=L'$
on those ranges.
