# A possible plateau and the geometry seen from its left

For an integer $A\ge4$ and $A<t<A+1$ let $X_t$ be the two-sided continued fraction shift
with all heights
$$
   h_i=a_i+[0;a_{i-1},a_{i-2},\ldots]+[0;a_{i+1},a_{i+2},\ldots]
$$
at most $t$. Use $d(t)$ for the Hausdorff dimension of the
fractional tails, $S$ for the support of its variation. Suppose
$$
  t\in S,\qquad (t,t+g)\cap S=\varnothing,\quad g>0,\qquad
  A<t<A+1.                                                 \tag{1}
$$
This includes the possible left endpoint of a constant interval of
$d$ anywhere in the unresolved part of the target. No gap of the
Markov spectrum at $t$ is assumed.

## A fixed graph and the measure on it

Write $s=d(t)$, with $11/20<s<1$. The lower bound comes from
the [uniform word estimates](../2026-12-28-absolutely/words.md).
The upper bound follows from the fixed fractional gap omitted
at every bounded-digit cylinder by bounded distortion.
We extend the
[frozen component argument](../2026-12-28-assouad/corners.md#a-frozen-principal-component)
as follows. Decrease $g$ if necessary to keep $t+g<A+1$ and use
an overlap graph $Y$ with
$$
                   X_t\subset Y\subset X_{t+g}.
$$
Indeed one may require the minimum over all extensions at
each site of a window of radius $k$ to be at most $t$, using
uniform contraction at large $k$. The pressures at $s$ are
all zero and the two sublevels have the same unique mixing
equilibrium probability by [periodic approximation](../2026-12-28-periods/README.md).

The equilibrium on $X_t$ lives on one strongly connected
component $P$ of $Y$, by ergodicity and recurrence. Its support
is **all** of $P$. Otherwise a finite word is omitted there,
and the [strict drop](../2026-12-28-components/support.md#1-dimension-facts)
at dimension $s$ contradicts equilibrium. Here the component
has dimension $s$ by the pressure bound above and by carrying an
equilibrium measure. This also follows from the entropy inequality
in [the pressure proof](../2026-12-28-periods/limits.md#1-the-equilibrium-state).
Mixing on the full support forces period one. In particular
$P$ is primitive, $P\subset X_t$, and its maximum is $t$,
since a smaller maximum would give constant dimension through an
open neighborhood of $t$. Take vertices
$v$ on $[-k,k-1]$ including the central digit $e_v$. The arms
from $v$ have fractional values $x\in D_v^-, y\in D_v^+$, with
all choices inside $P$ independent conditional on the vertex.
Let $x_v,y_v$ be their maxima. Put
$$
    E=\{v:e_v+x_v+y_v=t\}.
$$
This is finite and nonempty. At each of these vertices let
$\mathbf a^v$ be the corresponding unique maximizing word with
its mark at zero. Overlap vertices are unique given the word.
The two arms are eventually periodic by the extremal digit rule.

Write $m$ for Hausdorff measure in dimension $s$ on the line,
normalized using diameters. Each arm set is $s$-regular with
positive finite $m$-mass. For clarity, for every length $n$ the
sum of $Q(W)^{-2s}$ over paths of that length in $P$ lies between
positive constants, where $Q$ is the continuant of the digit
labels. This follows from pressure zero and bounded joins as in
[the path estimate](../2026-12-28-assouad/variation.md#avoiding-one-prescribed-path).
The same bounds apply for large $n$ and fixed endpoints.
An arm cylinder of word $W$ determines a path up to bounded
multiplicity. Its diameter is comparable to $Q(W)^{-2}$ by
bounded distortion and positive diameter in every terminal
state. Taking weak limits of the normalized sums gives cylinder
mass comparable to $Q(W)^{-2s}$. Stopping cylinders at diameter
$r$ are separated by $\gg r$ because the bounded digit intervals
are disjoint. This gives regularity by covering and the mass
bound, in both directions. In particular for subintervals of
length $r$ the mass upper bound $O(r^s)$ holds uniformly.

The equilibrium probability at $s$ on $X_t$ is
$$
   d\omega(v,x,y)=\frac1Z (e_v+x+y)^{-2s}
                       dm|_{D_v^-}(x)\, dm|_{D_v^+}(y),       \tag{2}
$$
with $Z$ the integral of the displayed density before normalization.
Indeed for adjacent vertices $v,w$ write $x'=1/(e_v+x)$ and
$y=1/(e_w+y')$. On that edge $h_0/h_1=(e_v+x)/(e_w+y')$.
Hausdorff measure transforms by the absolute derivative to the
power $s$ (bound the distortion on each piece of a fine
partition). Substitution gives invariance on each edge,
using the fixed overlapping digits as part of its restriction.
For a cylinder of $n$ successive digits the mass is comparable to
$Q(W)^{-2s}$ by the arm estimates and bounded vertex multiplicity.
Thus entropy cancels the integral of $s$ times the logarithm
of the contraction by bounded distortion, giving equilibrium.
Use [uniqueness and periodic approximation](../2026-12-28-periods/README.md)
for the full sublevel. In particular put
$$
             B=\int 2\log(e_v+y)\,d\omega(v,x,y)>0 .
$$

## A single representative for nearby visits

For $v\in E$ put $I_v=\{j\in\mathbb Z:h_j(\mathbf a^v)=t\}$.
With respect to the fixed maximizing word write $x_j,y_j$ for
its two arm values at site $j$, and define
$$
    L_0=1,\qquad L_{j+1}=L_j(a_j+x_j)^{-2}
                         \quad(j\in\mathbb Z).
$$
These coefficients refer to $v$, suppressed from the notation.
They decrease with ratio at most some $\theta<1$, uniformly.
All members of $I_v$ are even. In fact at an odd separation
the same sufficiently far change of a single arm moves the
two heights in opposite directions. One can hold the whole
segment fixed and make such a change by primitivity and
positive dimension in $P$. This contradicts the sublevel
constraint.

Either every maximizing word is periodic or none is, by the
[trace criterion](../2026-12-28-conjugates/README.md#2-trace-degree-and-periodicity).
In the second case all limiting periodic words along their
tails have maxima strictly below $t$. Indeed they belong to
$P$ and equality would give a periodic maximizing word. Thus
each $I_v$ in that case is finite, and in both cases there is
a uniform gap below $t$ at all non-tied sites of all the
$\mathbf a^v$. Choose an integer $m_0\ge1$ at least as large
as the distance between any consecutive ties in these lists.
Define
$$
  a_v=\begin{cases}L_{\min (I_v\cap\mathbb N_{>0})}&
                 \text{if this index exists},\\
                 0&\text{otherwise},\end{cases}\qquad
  b_v=\begin{cases}L_{\max (I_v\cap\mathbb Z_{<0})}&
                 \text{if this index exists},\\
                 +\infty&\text{otherwise}.\end{cases}
$$
In particular $a_v<1<b_v$. Let $A_r$ be the event under
$\omega$ that $h_0>t-r$ and $h_0$ wins the comparison with
all sites at distances $1$ through $m_0$, favoring the
earlier site at equality.

For a word near $\mathbf a^v$ put $U=x_v-x,\ V=y_v-y$.
At a visit $h_0>t-r$ one has $v\in E$, $U,V\ge0$, $U+V<r$
for small enough $r$. The word agrees on
$[-3l,3l]$ with $\mathbf a^v$ for $l=\lfloor c\log(1/r)\rfloor$
and a sufficiently small fixed $c>0$. This follows from the
positive first-digit gaps and the lower cylinder scale bound
for each length on the fixed alphabet. At any fixed $j\in I_v$
the first-order deficit is
$$
  t-h_j=L_j U+ L_j^{-1}V+O_j(r^2).                             \tag{3}
$$
The left multiplier comes from moving the left fraction by the
digit maps. The right multiplier is its inverse because the
product of the two derivatives is $(h_0/h_j)^{-2}=1$ at equality. More explicitly for $j>0$, the step
multipliers in absolute value are $(a_i+x_i)^{-2}$ and
$(a_{i+1}+y_{i+1})^2$ and their product is $(h_i/h_{i+1})^{-2}$.
The even parity gives both signs positive. Negative shifts
use the inverse changes.

It follows that the first-order winning condition at zero is
$$
                         a_v U\le V\le b_v U .                \tag{4}
$$
Indeed compare (3) with $U+V$. Only the nearest tied site
on each side is needed, since $L_j$ decreases. Sites not in
$I_v$ within the comparison window stay below the marked
height. Ties for actual arm values are null sets by strict
monotonicity of the difference in one variable near each
tie on the maximizing word.

There are no two visits of $A_r$ at distance $1\le j\le l$,
for all small $r$. For $j\le m_0$ this follows from the
comparison, including the tie rule. Otherwise the second
site has $j\in I_v$ by agreement and the uniform gap above,
and its own maximizing word is exactly the shift of
$\mathbf a^v$ by $j$. Indeed its local vertex is the same
and that vertex has only one maximizing word. Write $U_j,V_j$
for the two deficits there. We have
$$
 U_j=L_j U(1+O(r)),\qquad V=L_j V_j(1+O(r)),                 \tag{5}
$$
with uniform relative errors by distortion on the interval of
length $\le r$ in the input to the corresponding contracting
map, including for the backward transport from site $j$.
For zero to win against its next tie at $i$, comparison in
these coordinates requires $V\ge L_i U(1-O(r))$. To see
the relative form, the two maps for this bounded separation
are smooth locally, so (3) has separate errors $O(U^2)$ and
$O(V^2)$. For site $j$ to win against its preceding tie at $h$
one likewise needs $V_j\le (L_h/L_j)U_j(1+O(r))$.
Together they imply $L_i U(1-O(r))\le L_hL_j U(1+O(r))$.
But $0<i\le h<j$ and $L_j\le\theta$, so $U=V=0$ would
be necessary, contrary to the earlier-site tie rule at $j$.

For some $\xi_0>0$ we also have, uniformly for $j>l$,
$$
               \omega(A_r\cap \sigma^{-j} A_r)
                             \ll r^{2s+\xi_0}.               \tag{6}
$$
Here $\sigma$ is the left shift. Fix the two ideal words.
Require the stopped prefixes about zero through scale $C r$
on each arm, with $C$ a sufficiently large fixed constant.
They are prescribed by $U,V<r$ and digit separation (stop just
before that scale if necessary). They have cylinder mass
$O(r^{2s})$. The second right arm has a prescribed prefix of
the same scale. If it is disjoint from the segment at zero,
it costs another $O(r^s)$ even with intervening free digits,
by the cylinder comparison in (2) and bounded joins of
continuants, summing over the free digits. If it overlaps,
suppose first that $l< j$ lies inside the first right arm.
On removing $j$ digits from that arm, the remaining word
has scale $\gg r 2^j$ by the continuant bound. For consistent
prefixes the added digits therefore have scale $O(2^{-j})$,
costing $O(2^{-sj})$. This includes the case when the remainder
is empty. The estimates also hold with scale thresholds shifted
by bounded factors. Summing over finitely many ideal words gives
(6).

## Pressure from the one-site comparison

We claim for some $\xi>0$
$$
             B(d(t)-d(t-r))=\omega(A_r)+O(r^{2s+\xi}).         \tag{7}
$$
Take $0<\epsilon<\min(\xi_0,s)/3$ and
$n=\lfloor r^{-\epsilon}\rfloor$. Under $\omega$, an ordinary
visit $h_i>t-r$ has probability $O(r^{2s})$ by (2) and the
corner description. In a window of $n$ sites, a visit implies
a win somewhere in that window or an ordinary visit within
$m_0$ of the boundary. Indeed take the earliest highest site
in the window. Thus by (6) and the exclusion at shorter distances
the probability of at least one ordinary visit is
$$
    n\omega(A_r)+O(r^{2s}+n^2 r^{2s+\xi_0}).                 \tag{8}
$$

On periodic words of length $n$ in $X_t$, give each word weight
$\exp(-s\lambda(w))$ with starting points counted and
$\lambda(w)=\sum_{j=0}^{n-1}2\log(a_j+y_j)$. The mass of
words with a visit obeys (8) up to $O((\log n)r^{2s})$.
Here are details of the comparison. Drop $D=\lceil C\log n\rceil$
sites at either end, and truncate the arms tested on the remaining
sites at distance $\lfloor D/2\rfloor$. Apply
[periodic marginal convergence](../2026-12-28-periods/README.md)
to the entire resulting block with error $O(e^{-cD})$. Each
truncation can affect its test only in a band of width $O(2^{-D/2})$
about $t-r$, whose $\omega$-mass is $O(2^{-sD/2})$ by (2),
holding one variable fixed. Truncated upper and lower tests
therefore suffice on both sides by increasing $C$ to absorb
the factor $n$. Each dropped site costs $O(r^{2s})$ by using
the same single-window comparison after rotation. We do not
need a fixed tie rule for fully periodic maximizing words.

Write $\Delta=d(t)-d(t-r)=O(r^{2s})$ by the
[upper bound in terms of one site](../2026-12-28-ceiling/comparison.md#3-exact-positivity)
and (2).
The removed periodic mass is the difference of the sums for
$t,t-r$ at $s$. The first sum is $1+O(e^{-cn})$ and the second
is
$$
       1-n B(t-r)\Delta+O(n^2\Delta^2+e^{-c'n}).
$$
Indeed expand from the zero at $s-\Delta$ using $\lambda(w)=O(n)$
and the [estimate (20)](../2026-12-28-periods/limits.md).
Use Hölder continuity of $B$ and divide by $n$ in the two
evaluations of removed mass. This proves (7).

For the matching lower bound the same proof as for (6) gives
for two **ordinary** visits at distance $j\ge1$ the bound
$C r^{2s}(2^{-sj}+r^s)$, allowing a larger constant for a
bounded overlap at short distances. Each ordinary visit has
mass comparable to $r^{2s}$ by (2) and regularity of both
arms at a maximum. The number of ordinary visits in $n$ sites
has expectation comparable to $n r^{2s}$, and second moment
$O(n r^{2s}+n^2 r^{3s})=O(n r^{2s})$. Thus by Cauchy–Schwarz
the probability in (8) is at least $c n r^{2s}$, giving
$\omega(A_r)\gg r^{2s}$ and $\Delta\asymp r^{2s}$.

## The two arm measures

For each $v\in E$, for either arm write $D$ for the corresponding
set and $b$ for its maximum. Use $b'$ for its quadratic conjugate.
There is a measure $M_b$ on $[0,\infty)$, depending also on the
state and side, obtained as follows. Linearize with
$$
                 z=\frac{(b-b')(b-x)}{x-b'} .
$$
This is positive on the allowed side near $b$, with derivative
$-1$ at $b$. On a sufficiently small interval from zero $M_b$
is exactly Hausdorff $s$-measure on the transformed local set.
Write the maximizing path as a head followed by a repeating
cycle in the graph. Double the period if necessary so the
multiplier is positive. Inserting a cycle after the head acts
on arm values by a projectivity fixing $b,b'$. In $z$ it is
$z\mapsto e^{-\lambda_b}z$ with $\lambda_b=2\log\Lambda_b>0$,
where $\Lambda_b$ is the larger eigenvalue of the cycle matrix.
Here and below $\lambda_b$ is a log scale, independent of
the notation for the weight of a periodic word. This action
takes the set near $b$ onto itself locally at $b$, since enough
prescribed digits allow deletion of the cycle as well as
insertion. To track vertices unambiguously fix a further bounded
overlap of digits past the cycle. We may therefore extend
uniquely to the whole half-line by
$$
             M_b(e^{\lambda_b}J)=e^{s\lambda_b} M_b(J)
                        \qquad(J\subset[0,\infty)).           \tag{9}
$$
The measure is non-atomic, is $s$-regular on its support and is
singular, with zero in its support. In particular its mass
on $[0,h]$ is comparable to $h^s$ for all $h>0$. These facts
follow near zero by the regularity of the original set and
smoothness of the coordinate, then everywhere by scaling.
The phase measures
$$
        M_b^{[z]}(J)=e^{sz}M_b(e^{-z}J)
$$
are weakly continuous on compactly supported continuous tests
and periodic in $z$ with period $\lambda_b$.

Define
$$
 W_v=\{(u,w):u,w\ge0,\ u+w<1,\ a_v u\le w\le b_v u\},
 \quad
 \Phi_v(z_1,z_2)=
       (M_{x_v}^{[z_1]}\otimes M_{y_v}^{[z_2]})(W_v).         \tag{10}
$$
An infinite bound is omitted. The boundary carries zero mass.
More precisely every strip of width $\delta$ about any one of
the finitely many boundary lines inside a fixed compact box has
mass $O(\delta^s)$ uniformly in both phases by regularity.
Thus each $\Phi_v$ is Hölder continuous of exponent $s$, by
rescaling each coordinate and accounting for the smooth factor.

Equations (2), (3), (4), (7) and (9) now give, for some $\xi>0$,
$$
 \boxed{\displaystyle
 \frac{d(t)-d(t-r)}{r^{2s}}
     = F(\log(1/r))+O(r^\xi),\qquad
 F(z)=\frac{t^{-2s}}{BZ}
             \sum_{v\in E}\Phi_v(z,z).}                     \tag{11}
$$
Indeed in the linearizing coordinates divided by $r$, each
condition changes by $O(r)$ in its defining linear form, the
Jacobian factors are $1+O(r)$, and the height factor is
$t^{-2s}(1+O(r))$. The strip estimate absorbs the changes,
including those produced by ties. Equation (7) permits decreasing
$\xi$.

The function $F$ is a continuous function on a finite torus
evaluated along a linear flow. On the closure of that flow it
is bounded above and strictly away from zero by the two-sided
estimate proved below and (11).
Here we use that every point of the closure can be approached
at arbitrarily large times, by simultaneous recurrence on
circles. In particular the full set of subsequential limits
in (11) is a compact positive interval, possibly reduced to
one point. This follows also from connectedness of the closure
of the continuous orbit.
