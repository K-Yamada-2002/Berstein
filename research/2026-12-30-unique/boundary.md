# Local size of the boundary and of displacement components

Fix one graph. Use $\sigma=.256$ for cp35 and $\sigma=.255$
for nine. Write $K=K_o$, and use the set $A$ of parameters of
$gK\cap K\ne\varnothing$ in the [trace chart](../2026-12-30-duality/planes.md).
Work in the open ball of radius $1/2$.

**Local statement.** In every open set meeting $\partial A$ the
boundary points giving exactly one intersection have Hausdorff
dimension **strictly greater** than $2+\sigma$. In any open ball
$W$ in the chart meeting this boundary, the connected components
$C$ of $W\setminus A$ satisfy
$$
                      \sum_C(\operatorname{diam} C)^{2+\sigma}
                                  =\infty .                      \tag{10}
$$
In particular if displacements exist arbitrarily close to the
identity, both statements hold in every neighborhood of it.
The results also apply around boundary points at positive
distance, irrespective of (H).

## Gaps at many scales on a line

First let $S=f(K_i\times K_j)$ as in [the selection proof](selection.md).
In any open interval $I$ meeting a gap endpoint with a single
representation, including an outer endpoint, we get
$$
 \dim_{\rm H}\{u\in I\cap\partial S:\#f^{-1}(u)=1
                      \text{ on }K_i\times K_j\}>\sigma,
 \qquad \sum_{J}|J|^\sigma=\infty ,                              \tag{11}
$$
where $J$ ranges over the components of $I\setminus S$.
We can take $I$ bounded, by shrinking. Selection and
[the dimension proof](dimension.md) give the first assertion.
We explain the gap control needed for the second.

Select the initial B,B product with image strictly inside $I$.
At a stopping path $D$ of scale $\epsilon$ in the dimension proof,
its full product image has diameter $O(\epsilon)$ and is
separated from all other values coming from outside this product
by at least $c_1\epsilon$, with $c_1>0$ independent of $D$.
Indeed the initial separation is positive. At each earlier
path prefix $T$ ending just before a selected word, the finitely
many strict comparisons (3), (4) or direct order comparisons
give a uniform positive margin in the coordinates $p_s$.
For clarity, normalize the weights there to have maximum 1.
They range over a compact set with minimum at least $.999$.
All comparisons are strict on the entire closed shape interval
of the vertex. The signed output difference in the original
units includes the factor
$$
                 \frac{\text{const.}}{(d_T+s_0 b_T)^2}
$$
from $Z_B F_T$ written as an affine function of $p_s$,
and the partials on the initial square have a fixed positive
lower magnitude. This yields the claim since
$d_T\le d_D$ and $s_0 b_T\le d_T$.
Margins at different steps do not have to be multiplied.

There are $\gtrsim\epsilon^{-\sigma'}$ stopping paths,
with $\sigma'>\sigma$ from (5), by the probability bound.
The maxima of the corresponding products are distinct.
Each is the left endpoint of a different missing interval
of length at least $c_2\epsilon$ in $I$, for small $\epsilon$.
This proves the divergence in (11) by letting $\epsilon$ tend
to zero. It is important here that the gaps occur with controlled
size. Dimension of a boundary alone would not give this argument
if $S$ also had interior.

For instance apply this to $f(X,Y)=X+Y$ on $K_i^2$.
At either extreme, and at every other singly represented gap
endpoint, the levels with unique representation have the form $2x$.
Consequently arbitrarily near the corresponding $x$, the set of
points of $K_i$ which are not midpoints of any nonconstant
three-term arithmetic progression in $K_i$ has dimension
strictly greater than $\sigma$.

## Slicing the chart

Keep $(t,v)$ fixed. The section in $u$ of $A$ is given by
$$
                   u=f_{t,v}(x,y)=y-x-(x+y)t+vxy,\quad x,y\in K .
$$
Both partials are nonzero on the hull since $|t|+.8|v|<.54$.
Every gap endpoint of this section is represented by pairs of
cylinder endpoints, by the corner argument at each pair.
The set of cylinder endpoints is countable. For two distinct
ordered pairs, equality of the levels is a proper affine
condition or impossible. Indeed the constant and the coefficient
of $t$ already determine the pair. Thus outside a countable
union of lines in the $(t,v)$ plane **all** gap endpoints
are singly represented.

Inside $W$ choose a small product box about a point of
$\partial A$ witnessing a contact $(x_*,y_*)$. Take a nearby
displacement inside the box. For its $(t,v)$ coordinates we
can arrange that $f_{t,v}(x_*,y_*)$ remains inside the vertical
interval $I$ of the box. A displacement at the same chosen
$u$ and a contact level in $I$ now persist over an open disk
of base parameters by openness and continuity, respectively.
Thus there is a gap endpoint inside $I$ for each base parameter
in this disk, and (11) applies off the exceptional lines.
Boundary on these lines of slicing implies boundary in the
whole chart, since each point in question is itself in $A$ and
is a limit of displacements.

To see the dimension increase by 2 directly, fix $\sigma''$
strictly between $\sigma$ and the uniform $\sigma'$ in (5).
If the $(2+\sigma'')$-dimensional Hausdorff measure of our
unique boundary set were zero, cover it for each $n$ by balls
of diameters below $2^{-n}$ and total $(2+\sigma'')$ cost
below $2^{-n}$. Integrate the total $\sigma''$ costs of balls
meeting each vertical line over the disk. The integral summed
over $n$ is finite by the area bound for projected balls.
Thus on almost every such line the $\sigma''$ costs tend to
zero. This contradicts the slice dimension at least $\sigma'$.
This argument does not require measurability of the function
giving the dimension of a section.

Finally the components in (10) are open and countable in
number. Each is convex. On the component every contact equation
has constant strict sign, and the segment between any two points
preserves all these signs and stays in $W$. Hence the interval
gaps in the box on a given line come from distinct components.
The integral over the disk of the sum of their lengths to the
power $\sigma$ is bounded above by a constant times the left
side of (10), since each component projects to area at most
a constant times its squared diameter. The integral is infinite
by (11) (equivalently integrate the upper bound by projected
components, a countable sum of measurable functions). This
proves (10).
