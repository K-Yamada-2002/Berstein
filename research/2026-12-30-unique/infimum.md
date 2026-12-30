# The displacement radius as an infimum over four words

Use the [trace chart](../2026-12-30-duality/planes.md) and let $R$
be the infimum of the norms of displacements of $K=K_o$ in this
chart on the open ball of radius $1/2$. For both graphs
$R<.147459245$ by the [rational test](lock.py). Let $\mathcal T$
be the set of maps (6) of [the four-word test](four.md) of norm
less than $1/2$ with only the prescribed contact. We have
$$
                         R=\inf_{g\in\mathcal T}\|z(g)\|.      \tag{9}
$$
Neither infimum requires the existence of a minimizing word.
In fact no member of $\mathcal T$ attains $R$.

## An isolated-tail map is approached from smaller radii

Write $g=g_z\in\mathcal T$. With $U,V$ as in (6) the only
contact is $(x,y)$ in those two cylinders. In the coordinates
of (8) at its level $b$, the two partials point the same way
on the product of the two fraction tails (the parity condition).
Inside this product (7) showed that whenever either next digit
differs from 3 the absolute value of $f_a-b$ is at least
$.01/L_V(s)^2$. The sum in (7) then has positive sign by
the same bounds. Repeat the argument inside the pair of copies
starting with $j$ further threes. The new lower bound is
$.01\lambda^j/L_V(s)^2$ where $\lambda=(3+\gamma)^{-2}$.
The sign of $f_a-b$ at the **first** departure alternates
with $j$. Every such departure also has absolute value bounded
above by $2\lambda^j/L_V(s)^2$.

We need an actual gap of values with a size comparable to
$\lambda^j$. Here is a way to get it without relying on the
coarse constants just given. On the whole pair of suffixes both
starting in 3, each lies in $[.265,.307]$, so its positive
summand in (7) is at most $.005$. If either does not start
in 3 the sum exceeds
$$
             .057/(1+.8\cdot.057)-.038/(1-.8\cdot.038)>.015.
$$
Consequently the interval $[.011,.014]$ is missed by the sum.
After $j$ threes, the corresponding signed interval, scaled by
$\lambda^j/L_V(s)^2$, is missed in the entire product. Earlier
departures have strictly greater absolute value. Outside this
product the continuous difference has a positive minimum in
absolute value.

Along the radial path $z(h)=(1-h)z$ the affine parameters can
change. To see that the gaps persist there, write
$D_z(X,Y)=(1+t)X+u-(1-t+vX)Y$. On $K^2$ the ratio
$D_z/(f_a-b)$ extends to a smooth nowhere zero function.
Indeed after clearing the two positive denominators in (8)
the two equations are nonzero scalar multiples of the same
bilinear form. Divide $D_{z(h)}$ by this function, giving
$$
             f_a-b+h\,E(X,Y)
$$
for a continuous $E$. We have $E(x,y)\ne0$, since
$D_0(x,y)=x-y\ne0$. To check the last inequality, equality
would make one of the two finite prefixes a continuation
of the other by $k\ge1$ threes. But (6) gives
$g'(x)=((c_U\gamma+d_U)/(c_V\gamma+d_V))^2$ in bottom-row
notation. For such prefixes this is $(3+\gamma)^{\pm2k}$.
On the chart ball $|t|+.8|v|<.54$ and
$7/8<\det g_z<9/8$, ruling out both possibilities.

Choose the parity of $j$ so that $-E(x,y)$ has the sign of the
missed interval, and $h_j>0$ so that $-h_j E(x,y)$ is its midpoint.
Then $h_j\to0$. A contact along a subsequence would have to
converge to the unique pair at $z$, hence $-h_j E(X,Y)$ would
still be in that interval. This is impossible. Thus $\|z\|>R$.

## Approaching the radius with isolated-tail maps

Use $A,B$ for the contact sets with $K, JK$ in the trace chart,
respectively. Take any $R<r<1/2$. In $\|z\|<r$ there is a point
of $B\setminus A$. Otherwise the isometry induced by $J$ gives
equality of $A,B$ on the ball, which forces the ball to be
contained in $A$ by the
[transverse plane argument](../2026-12-30-duality/planes.md).
Take such points $z_j$ with $r\downarrow R$. Approximate their
opposite contact pairs by those with the prescribed eventually
constant tails, moving $z_j$ within the open set of displacements,
still in the ball of radius $r$. After passage to a subsequence
they converge to $z_*$ of norm $R$. Necessarily $z_*\in A$,
since the identity is in $A$ and the set of displacements is open.

Fix one witnessing plane of $A$ at $z_*$. Its distance from
$z_j$ tends to zero. Its intersection with the specified
opposite plane through $z_j$ is also at distance tending to zero,
by the uniform transversal angle of the two types of planes.
Hence in the affine coordinates $(a,b)$ on that opposite plane
used in (8), there is a contact with affine parameters within
$o(1)$ of those for $z_j$. The coordinate change and its inverse
are uniformly continuous here. In fact the maps in the compact
limit have determinant bounded away from zero and the conjugated
maps $p_s g p_r^{-1}$ are affine and invertible. The same holds
throughout a small neighborhood on each indicated plane.

The small generic change in slope in [the corner
construction](four.md#from-a-failure-of-h-to-an-isolated-corner)
can be taken $o(1)$, retaining displacement. A fixed pair
of contact points for nearby parameters gives a contact level
at this new slope still within $o(1)$, by continuity of (8).
Thus the nearest gap endpoint is also within $o(1)$. The rest
of the construction of (6) makes arbitrarily small further
changes in the map, giving members of $\mathcal T$ of norms
tending to $R$. This proves (9), including the case $R=0$.
