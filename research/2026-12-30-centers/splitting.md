# Splitting a single contact into two nearby contacts

For each graph and **either** of the two fields
$$
                         \mathbb Q(\sqrt{26}),\quad
                         \mathbb Q(\sqrt{2805}),               \tag{8}
$$
the following vertices are dense in the boundary of the set of
parameters giving intersection, relative to the open chart.

* The vertex is in the closure of a single displacement
  component and gives exactly three contacts.
* Each of the three contact pairs has both coordinates in
  the chosen field, given by finite paths to the maximum of the
  associated cycle. The matrix of trace two lies in that field.
* The signed contact planes at the vertex are independent.

Here “a single displacement component” means that one component
approaches the vertex, with the three specified signs. It does
not exclude sequences of other components at the same point.
In particular this statement does not follow from density of
algebraic numbers in the real line.

## Persistence of the selected products

Work with an extremal product $P$ at one of the contacts of
a component boundary point $z_0$. As in [the descent
proof](descent.md), write $f_z=sD_z$ with sign such that the
representing pair $p_0$ is the unique minimum of $f_{z_0}$ on
$P$. The sign and the location of the minimum are unchanged
for nearby $z$. The following form of [selection by the two
cycles](../2026-12-30-unique/selection.md) will also be useful
for [dimension](multiplicity.md).

There is a sequence of products $P_j\subset P$ shrinking to
$p_0$, each parametrized by two B tails with coordinates
$\xi=Z_B(X),\zeta=Z_B(Y)$. After an output sign, translation
depending on $z$, and a common scaling for both coordinates,
$f_z$ in these charts tends to $\xi+\zeta$ in $C^1$ on the
unit square as $j\to\infty$ and $z\to z_0$ jointly.
For all sufficiently large $j$ and all $z$ in one fixed
neighborhood of $z_0$, the whole range on $P_j$ is separated
from the other values on $P\setminus P_j$. The size of this
separation need not be uniform in $j$.

We justify the joint limit and fixed neighborhood carefully.

1. Start with the prefixes to the extremal cycles of the two
   chosen endpoints. Outside those prefixes there is strict
   separation from the value at the old corner by compactness.
   Repeat the two cycles with powers chosen by (1) of the
   selection proof, using the partials **at the limit** to
   specify the limiting ratio. Both powers can tend to infinity.
   Subtract the actual value of the base corner for each $z$.
   On any fixed bounded rectangle of nonnegative normalized
   inputs, the mean value theorem and continuity of the
   partials give the same limiting linear function along
   every sequence $z_j\to z_0$. For points missing a chosen
   repeat the monotonicity bound at $\gamma_X$ or $\gamma_Y$
   in the selection proof has the same strict margin.
2. For any transition in the selection table take the step
   dictated by the **limiting** ratio. All required comparisons
   have strict margins at that ratio, including at internal
   endpoints of the subintervals. The half-open row is used
   only at a fixed limit below 1. At 1 for B,B use the direct
   final product. The chosen rectangle may now be restricted
   to fixed further prefixes at its new corner. Outside them
   within this rectangle the limiting function is separated from
   that corner, by monotonicity and compactness. The functions
   on the new coordinates still converge in $C^1$, with
   nonvanishing limiting partials at the origin. Thus step 1
   applies again with the new limiting derivatives, using the
   same sequence index and both new powers tending to infinity.
   At equal types the chosen exponent difference is fixed.
   No rate on an earlier joint limit is needed.
3. The mixed step makes the two limiting partials equal at B,B.
   At most one A,A to B,B step and one step to distinct types
   are needed before this. The final B repeats have equal powers
   once the scales agree (include the fixed offset when
   starting with B,B). The full range $[0,2]$ in the limit
   lies below the exterior threshold 2.29. The product thus
   obtained is isolated from all earlier alternatives.
   For each finite choice of prefixes these are compact
   comparisons. A failure of the asserted uniform neighborhood
   for arbitrarily large indices would give a sequence
   $j_n\to\infty$, $z_n\to z_0$ contradicting the strict
   normalized comparisons just proved. The same argument
   makes the ratio of the global lower and upper partial
   magnitudes greater than $.999$ on the final square.

This proof uses the convergence of rescaled derivatives, not
persistence of a small absolute gap under perturbations larger
than the gap.

## A pair of equal corner values in the limit

Apply the following table to $\xi+\zeta$ at B,B. In the two
choices of order $(w,v),(v,w)$ take either both lower or
both upper endpoints in $Z_B$ coordinates. The two values
then coincide. In every other product rectangle for the
specified cut, **the entire range** is strictly separated
from this value.

|terminal type|corner|denominator cut|$w$|$v$|other rectangles|
|---|---|---:|---|---|---:|
|A|lower|10|`1113`|`322`|2702|
|A|upper|10|`11211`|`213`|2702|
|B|lower|5|`1213`|`133`|439|
|B|upper|5|`1113`|`1213`|439|

[The check](ties.py) uses [the same enclosures](../2026-12-30-unique/anchors.py)
and partitions at the first denominator reaching the cutoff.
The two selected endpoint arguments differ strictly. For all
other rectangles compare the lower sum with the upper enclosure
of the tie, and conversely. The minimum of the better margin,
also testing against 0 and 2, exceeds .000217 in both graphs.
The two endpoints of each row lead to the indicated **same**
cycle type, hence belong to the corresponding field in (8).
[Counts and entry words](ties.json), using $10^{-12}$ for
the coordinates and margins.

## Enforcing the tie and the zero level together

Suppose $z_0$ is in the closure of a component and has $k=1$
or 2 contacts. Use $P_j$ at the first contact. Let $p_j,q_j$
be the two pairs in the original fraction plane specified by
one row of the table in $P_j$. We will retain the other
contact, if present, at its original pair.

For $p=(x,y)$ write $L_p(z)=D_z(x,y)$. Solve the affine
conditions
$$
 L_{p_j}(z)=0,\quad
 \frac{L_{p_j}(z)-L_{q_j}(z)}{|p_j-q_j|}=0,
 \qquad L_{p'}(z)=0\quad\text{if there is a second pair }p'.
                                                               \tag{9}
$$
After taking a subsequence, the unit secants converge to a
nonzero $v$. The second functional converges to
$\partial_v D_z(p_0)$. Its value at $z_0$ is zero.
Indeed the difference of the two normalized values tends
to zero by the tie. The Euclidean length of the secant
is bounded below by a positive constant times the inverse
output scaling. To see this, in the final square take just
the difference in $\xi$, holding $\zeta$ fixed. Its magnitude
in the limit is the fixed difference of the two chosen
endpoint arguments. In original inputs this change in $f$
is bounded by a constant times the distance between the two
first coordinates. Hence the second left side of (9) at
$z_0$ tends to zero.

Thus $v$ is tangent to the graph of $g_{z_0}$ at $p_0$,
with nonzero first component. The limiting affine equations
are independent. The first and second prescribe value and
first derivative at one input. The optional third prescribes
value at a different input. In infinitesimal postcomposition
coordinates these prescribe the value and derivative of a
quadratic polynomial at one point and possibly its value at
another, with invertible triangular changes of coordinates.
For the derivative assertion use
$D_z(x,y)=(1-t+vx)(g_z(x)-y)$, where $v$ in this displayed
identity is the chart coefficient. The factor is positive
and the graph at the limit has positive slope.

Complete the limiting rows to a basis if needed, keeping
the added equations fixed at their values on $z_0$. Then
(9) has solutions $z_j\to z_0$ by continuity of matrix
inversion. At $z_j$ the two selected pairs are exactly at
level zero. By the joint limit and strict table inequalities,
no other rectangle in the selected B,B product can contribute.
Within each of the two selected rectangles the designated
corner is unique by monotonicity. The rest of $P$ is
excluded by isolation of $P_j$. The other old corner, if
any, still contributes exactly one pair by monotonicity.
The remaining old products stay away from zero.

There are therefore exactly $k+1$ contacts, all of them
one-sided corners. Their planes are independent by
[the evaluation argument](descent.md#independent-signed-distances).
Choosing the strict sign into each of the $k+1$ exterior gaps
at once makes the contacts disappear. The other products
retain their signs by compactness for **this fixed** $j$.
It follows that $z_j$ is on a component closure. When
$k=2$ it is a vertex.

## Density

In any open set meeting the boundary, choose two nearby
points, one displacing and the other giving contact, in a
smaller ball. Move on the segment to the first contact.
This is a point of the closure of one displacement component.
That component has a finite description by half spaces in
the chart. Arbitrarily nearby there are relative interior
points of facets. At such a point there is exactly one
contact, because the planes of any two distinct contacts
are independent and all contact equations have fixed weak
sign on the facet.

Apply (9) twice, in the same chosen field. After the first
application both contacts are in that field. The second
application keeps one of these and creates two more in
the field. The three equations at the final vertex therefore
give its trace-two coordinates in that field by ordinary
linear algebra. This proves density. In particular, for
each field separately, (H) holds exactly when some identity
neighborhood contains none of these vertices.

## An infimum over triples, in either field

In fact in either graph fix either field in (8).
Take all triples of distinct input endpoints and distinct output
endpoints from the corresponding cycle, paired in increasing
order. Solve the three contact equations, keeping solutions in
the chart. Require each pair to be at the appropriate opposite
extremes of its two cylinders for one of the signs, and require
that there are no other contacts. The last condition admits a
finite certificate whenever it holds. Take small, pairwise
disjoint products at the three pairs. On them monotonicity
proves uniqueness at each corner. Outside these products
compactness gives strict signs at sufficiently fine finite
partitions. All endpoints and comparisons there are in the
compositum of (8). Such a triple gives a vertex on a component
closure by independence. The converse for the vertices just
constructed follows from the proof above.

The infimum of the chart norms of these triples is **exactly**
the displacement radius $R$ and is not attained. Indeed they
belong to displacement closures, so cannot be below $R$.
Along the segment from any displacement toward the identity,
the first contact is a boundary point of no larger norm.
The [rational example](example.md) ensures $R<1/2$. Density
now gives equality. If a triple attained the infimum, it
would minimize norm on a component closure, contrary to
[descent](descent.md). The identity itself cannot have just
three contacts. As for (6), no finite stopping scale near
zero follows from this argument.
