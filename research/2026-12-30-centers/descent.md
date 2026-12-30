# Moving inward across a simple boundary point

Use the [same two graphs and chart](centers.md).
Let $z_*\ne0$ be on the boundary **in the chart** of one
component $C$ of displacements. Suppose $z_*$ minimizes
norm on $\overline C$, and $g_{z_*}K\cap K$
consists of at most three points. Then there are infinitely
many other components approaching $z_*$ with points at
strictly smaller norm. In particular an internal component
whose vertices each have only three contacts cannot have
distance to zero equal to the infimum over all displacements.

The distinction between a boundary point of one component
and a general limit of displacements is essential.

## Gaps at a corner, in relative size

In the finite partition used for (1), the only pairs giving
zero at $z_*$ are individual corners. Indeed each sign on the
product holds weakly, with equality possible only at its
specified greedy corner by strict monotonicity. Let $(x_i,y_i)$
be these corners with assigned signs $s_i$. There are finitely many
without any assumption on the number of active constraints.
On the corresponding product of cylinders use the function
$$
    H_{i,z}(X,Y)=s_i(D_z(X,Y)-D_z(x_i,y_i)).
$$
It has minimum zero, and is comparable to
$|X-x_i|+|Y-y_i|$ with uniform positive comparison constants
for all $z$ in the ball, by the two partial derivatives.

For each $i$ there are numbers $a_i<b_i$ with $a_i>0$,
and arbitrarily small $\epsilon_j>0$ so that
$$
          [a_i\epsilon_j,b_i\epsilon_j]\ \cap\
             H_{i,z_*}(\text{product})=\varnothing.          \tag{7}
$$
Here is why the **relative** gap follows from the
[selection proof](../2026-12-30-unique/selection.md).
Absorb the two finite prefixes into the function, so the
hypotheses at the isolated minimum hold. After reaching the
greedy cycles, apply the first localization in that proof.
For equal types take the fixed limiting ratio in
$[\sqrt{\eta_X},1]$ and for mixed types take $.00601$.
The mixed ratio is obtained as a limit, as before.
In each row of the selection table a corner is strictly
separated from every other rectangle and also lies strictly
between 0 and the upper bound in (2) there. At the limiting
ratio choose a small nondegenerate closed interval on its
exterior side, with strict margins throughout, still strictly
between the same bounds. For the half-open row the limiting
ratio used there is strictly below 1. In the special B,B case at
ratio 1 one can instead take $[2.05,2.2]$, since the whole
limiting sum is at most 2 and the outside bound is 2.29.
In all cases these fixed gaps in normalized coordinates
persist at sufficiently large powers. Undoing the normalization
gives (7). No rate of approximation in the mixed step is needed.

The same statement holds after reducing the interval by a
fixed fraction at both ends, uniformly for all $z$ sufficiently
close to $z_*$. Indeed
$$
 |H_{i,z}-H_{i,z_*}|
 \le C\|z-z_*\|(|X-x_i|+|Y-y_i|)
 \le C'\|z-z_*\| H_{i,z_*}.
$$
In particular the size of the parameter neighborhood need
not shrink with $j$. There are only finitely many products
and all products without zero at $z_*$ retain their strict signs.

## Independent signed distances

Suppose there are $k\le3$ contacts. They have distinct $x_i$
and distinct $y_i$ by invertibility. The linear functionals
$$
        l_i(d)=s_i\big((x_i+y_i)d_t+d_u-x_i y_i d_v\big)
$$
are independent. At $z_*$ they are nonzero multiples of
the differentials of evaluation $g_z(x_i)$. Postcomposition
by an infinitesimal projectivity gives an arbitrary quadratic
polynomial evaluated at the distinct $y_i$, proving the rank
claim by interpolation. We have $s_iD_z(x_i,y_i)=l_i(z-z_*)$.

Within a sufficiently small neighborhood of $z_*$ one can
make each $l_i(z-z_*)$ either strictly positive, or the
negative of a point of the reduced intervals in (7).
Each such choice gives a displacement. Indeed a zero of
$D_z$ inside that product would require
$H_{i,z}=-l_i(z-z_*)$. The independent choices can be made
as small as desired, and any signed distances chosen negative
give components different from $C$.

To see the strict decrease, take $L(d)$ to be the derivative
of $\frac12\|z\|^2$ at $z_*$. It is nonzero. By minimality $L(d)\ge0$
whenever all $l_i(d)>0$, since small positive steps enter
$C$. By continuity the same holds with weak inequalities.
Thus $L$ vanishes on the common kernel, and in the expansion
$L=\sum c_i l_i$ all $c_i\ge0$ by independence. Choose
$i$ with $c_i>0$. Choose $d$ having $l_i(d)=-1$ and
all other coordinates $l_j(d)$ positive and small enough
to retain $L(d)<0$. Then there are arbitrarily small
$t>0$ with $z_*+td$ a displacement, by using (7) for the
single crossed corner. The norm strictly decreases for
all sufficiently small $t$ by the directional derivative.

The displacement points can be chosen in distinct components.
Along the chosen ray each has the same sign opposite to $C$
at the crossed corner. Between its negative level and zero
there are strictly positive values of $H_{i,z_*}$ tending to
zero by perfectness. Choose one smaller than half the magnitude
of the negative level and then choose the next magnitude much
smaller still. By the relative bound above the corresponding
fixed pair has opposite signs at the two points and on the
respective sides of this subsequence. Thus the components
are distinct.

Finally a nonempty bounded polytope has a vertex on every
face. Every contact at a relative interior point of a face
remains a contact at each of its vertices, since the contact
equation is affine of one weak sign on the entire polytope.
Consequently if every vertex has only three contacts, the
minimizer on the closure also satisfies the hypothesis.
The identity cannot be such a minimizer because it gives
infinitely many contacts.
