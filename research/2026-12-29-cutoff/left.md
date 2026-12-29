# The finite tests on the lower part of a gap

Fix a gap $(a,b)$ of $M$ with $4<a<b$ and choose $a<c<b$.
Use [the finite test](ties.md). If (2) holds, then for all large
$Q$ the set $M[Q]\cap(a,c]$ is empty. Otherwise there are
constants $C_1,C_2>0$ such that for all large $Q$
$$
 [a,a+C_1/Q^2]\subset M[Q],\qquad
                M[Q]\cap[a,c]\subset[a,a+C_2/Q^2].               \tag{4}
$$
There is no claim of a single component on the entire outer band.

## A long segment from any finite solution

We record the estimates also for the [upper part of the gap](right.md).
Use solutions with $4<a\le t\le b$ and take
$x=z+t/2\bmod 1$ in $[0,1)$, $a_0=\lfloor t-x\rfloor$, $y=t-a_0-x$.
Both $x,y$ belong to $(0,1)$ as zero violates the denominator-one
condition. Rational roots have reduced denominator $>Q$ by the
same test at their denominator. Take standard finite expansions
if necessary.

Write the continued fractions of $x,y$ outwards on the right
and left of digit $a_0$. On each arm stop at the first prefix
whose continuant exceeds $Q$. The digit **at** this crossing is
still tested. Indeed the convergent through the preceding digit
is tested, and the change-of-cut identity $|F|=t/h_j$ holds
at each included digit by the finite matrix calculation in
[the circle proof](../2026-12-28-forms/criterion.md#1-all-denominators).
It works also at the last digit of a finite expansion.
All included digits are bounded by $A=\lfloor b\rfloor$. On
either side the stopped length is between
$\log Q/\log(A+1)$ and $C\log(2Q)$ by continuant bounds,
and its continuant belongs to $(Q,(A+1)Q]$.

Extend the segment to a bilateral word $w$ over $1,\ldots,A$
by all ones on both sides. Then
$$
                  |h_0(w)-t|\le 2/Q^2.                          \tag{5}
$$
At positions at distance at least $m$ from both ends of the
segment the height is at most $t+2^{2-m}$. This follows from
$\ell_U=d_U^{-2}\le 2^{1-|U|}$ and the common digits up to the
ends. In particular we have a segment of length $\gg\log Q$
in each direction on which all heights are at most
$t+O(Q^{-\xi})$ for some fixed $\xi>0$.

## Upper bound near the left endpoint

Write $X_v$ for the bilateral subshift with all heights at most $v$.
For $t\le c$ we have $X_c=X_a$, a subshift of finite type by
[the left endpoint lemma](../../theory/verified/gap-endpoint-fibers.md#1-a-finite-local-marker-and-the-left-endpoint).
Choose $k$ large enough that every word of length $2k+1$ occurring
in $X_c$ forces its central height strictly below $b$ with a uniform
margin, regardless of the exterior on our alphabet. The resulting
overlap graph presents $X_a$.

There is a fixed $m_0$ such that every radius-$k$ window inside
the stopped segment at distance at least $m_0$ from the ends
is a window of $X_c$. Otherwise take a sequence of counterexamples
at distances tending to infinity. Center and take a bilateral limit,
using the bound at distance $m$ above, to get a member of $X_c$
with a forbidden window. Thus, after trimming a constant number
of digits, we have a path in the presentation. The vertices
and edges actually occur in bilateral paths by the choice of
windows. A finite path therefore extends on both ends. The
retained continuants on both sides are $\gg Q$, since only a
bounded number of bounded digits were deleted. The infinite
extension has central height at most $a$ and differs in that
height from $t$ by $O(Q^{-2})$. This proves the second inclusion
of (4) without any arithmetic assumption.

## Sharpness and the two cases

When (2) holds, the [finite one-sided theorem](ties.md#finite-one-sided-gaps)
removes even that remaining band to the right of $a$. Otherwise
every centered witness at $a$ is nonperiodic and both arms are
eventually periodic by the finite graph extremum argument in
the left endpoint lemma. The limiting periodic heights on either
side are strictly less than $a$. Otherwise a shift limit produces
a periodic witness, contrary to the dichotomy. Thus all sites
other than the center and a possible single tie are bounded away
from $a$. Apply (3) at $a$ to obtain the first inclusion of (4).
