# The largest separation in a connected component

Take $K=K_o$ for either cp35 or nine and the
[trace-two chart](../2026-12-30-duality/planes.md)
$$
 g_z(x)=\frac{(1+t)x+u}{1-t+vx},\quad
 z=(t,u,v),\qquad \|z\|^2=2t^2+u^2+v^2<1/4 .
$$
Write $D_z(x,y)=(1+t)x+u-(1-t+vx)y$ and
$$
           E(z)=\min_{x,y\in K}|g_z(x)-y|.
$$
Call a component $C$ of $E>0$ **internal** if its closure
is contained in the open chart ball. We first prove that
every such component has a unique point maximizing $E$, which
we call its center. The definition uses distance on the line,
not a Euclidean inradius in the chart. The characterization is
by four endpoint pairs with alternating signs.

## Finite description

The signs of $D_z(x,y)$ are constant throughout $C$ for
each pair of points. Fix some $z_0\in C$. As in
[the earlier description of components](../2026-12-28-chambers/components.md),
partition $K^2$ into pairs of cylinders fine enough to have
a single sign on each product at $z_0$. The signs persist
on the whole of $C$. Conversely the region on which all these
strict signs hold is convex, so it equals $C$. The denominator
is positive on $[1/4,4/5]$ and the derivative of $g_z$ is
positive. Indeed $|t|+.8|v|<.54$ and
$7/8<\det g_z<9/8$. Thus each product requires just the sign
at one corner. For positive sign take the least $x$ and the
greatest $y$ and for negative sign take the greatest $x$ and
the least $y$. A corner is specified by a pair of **actual**
greedy endpoints, one from each cylinder.

It follows in particular that an internal component is the
interior of a bounded polytope. The closed half spaces give
its closure, since convex combination with a point of $C$
gives strict signs. No point outside the ball can satisfy
the closed half spaces either, by the same segment argument.
On $\overline C$,
$$
          E(z)=\min_i s_i (g_z(x_i)-y_i)                     \tag{1}
$$
where $i$ runs over this finite corner list and $s_i=\pm1$
is its assigned sign. For each pair in a product,
$s_i(g_z(x)-y)$ attains its minimum at the same corner.

## Necessity of alternation

An internal component has a positive maximum of $E$, attained
in $C$ by compactness and continuity. Fix a maximizer $z$ and
write $e=E(z)>0$. Consider the active pairs attaining (1).
They have distinct $x$ and distinct $y$, after removing
duplicates. For example a positive sign forces $x$ to have
a left gap in $K$ and a negative sign forces a right gap.
There are no isolated points in $K$. Thus opposite signs
cannot use the same $x$. Equal signs and the same $x$
would give identical pairs. The argument for $y$ is the same.

The order of the $x$'s is also that of the $y$'s. Otherwise
take $x<x'$ but $y>y'$. Since $g_z$ is strictly increasing,
$$
         -e\le g_z(x)-y < g_z(x)-y' < g_z(x')-y'\le e ,
$$
contradicting the definition of $e$. This argument uses
all pairs in $K^2$.

If the signs in this order change at most twice, there is a
real polynomial of degree at most two with exactly the
required strict signs on the ordered images $g_z(x)$.
Place a single root between successive blocks and choose
the global sign. Postcompose $g_z$ by a curve of projectivities
through the identity whose derivative in the curve parameter
is this polynomial.
The tangent at the identity in the direction $(a,b,c)$ is
$b+2ax-cx^2$, giving every needed polynomial. Renormalize the
matrix to trace two. For a small positive parameter all active
values strictly increase in (1), while all other values remain
above the old minimum by finiteness. This is impossible.
Consequently there are at least four pairs in the order
$$
 x_1<x_2<x_3<x_4,\qquad y_1<y_2<y_3<y_4,\qquad
         g_z(x_j)=y_j+s_j e,\quad s_j=(-1)^{j-1}s_1 .        \tag{2}
$$

Conversely, if $z\in C$ realizes (2) at $e=E(z)>0$, it is the
unique maximizer on $C$, even when $C$ reaches the chart
boundary. In fact if $z'\in C$ also has $E(z')\ge e$, the
numerator of $g_{z'}-g_z$ with the positive common denominator
has degree at most two and the four prescribed signs weakly.
Such a polynomial $p$ is zero. The coefficient of degree three
in its Lagrange interpolation is
$$
            \sum_{j=1}^4 p(x_j)/\prod_{k\ne j}(x_j-x_k)=0 ,
$$
with terms all of the same weak sign. Thus $z'=z$. The
characterization concerns the maximum in a single component.

## Computing the candidate

For four increasing inputs let
$$
 B(x)=\frac{(x_2-x_1)(x_4-x_3)}{(x_3-x_1)(x_4-x_2)}\in(0,1).
$$
Put $a=y_2-y_1$, $b=y_4-y_3$, $c=(y_3-y_1)(y_4-y_2)B(x)$.
The invariance of this cross ratio follows at once on writing
the difference of two values of a projectivity. In (2) we get
$(a-2s_1e)(b-2s_1e)=c$. The two factors must be positive.
Thus
$$
       e=\frac{s_1(ab-c)}{a+b+\sqrt{(a-b)^2+4c}}.             \tag{3}
$$
Reject nonpositive answers and any violation of the strict
order of the four $y_j+s_j e$. Solve the first three linear
equations $D_z(x_j,y_j+s_j e)=0$ in $z$. Reject singular
systems, a failure of the fourth equation or parameters
outside the ball. For a true candidate the system is
nonsingular. Otherwise more than one invertible projectivity
in the chart would map the same three distinct arguments
to the same three images.

The greedy endpoints all belong to
$F=\mathbb Q(\sqrt{26},\sqrt{2805})$ by the
[two extreme cycles](../2026-12-30-unique/selection.md).
Hence the center and maximum have joint degree at most 8
over $\mathbb Q$. A component can have further active pairs,
but no larger field is needed. The final test is $E(z)\ge e$.
[This is a finite test even at exact ties](criterion.md).
