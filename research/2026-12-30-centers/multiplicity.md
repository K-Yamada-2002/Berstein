# Local dimension at each of three multiplicities

Let $\sigma=.256$ for cp35 and $\sigma=.255$ for nine as in
[the synchronized pressure bound](../2026-12-30-unique/dimension.md).
For any open set $W$ meeting the boundary of the chart contact
set $A$ and for each $1\le k\le3$,
$$
      \dim_H\{z\in W\cap\partial A:\#(g_z K\cap K)=k\}
                              >3-k+k\sigma .                 \tag{10}
$$
Here the dimensions are in the full three-dimensional chart.
In particular if (H) fails, these three lower bounds hold in
**every** neighborhood of the identity.

## Simultaneous choices

By the [splitting argument](splitting.md), inside $W$ there is
a point $z_0$ on a component closure with exactly $k$ contacts
at independent one-sided corners $p_i^0$, $1\le i\le k$.
One can stop at any of the three steps in that construction.
Use disjoint products $P^i$ of cylinders from the corresponding
finite sign partition. All remaining products have a fixed
margin at $z_0$. Write $s_i$ for the sign on each $P^i$.

Apply the [joint selection](splitting.md#persistence-of-the-selected-products)
at each corner. There is a single small neighborhood of $z_0$
with the required separations and global partial ratio above
$.999$ for all sufficiently late selected B,B products.
Choose one sufficiently late product $Q^i$ in each $P^i$.
Let $E_i\subset K_B$ be a copy of the synchronized path set
from [the dimension proof](../2026-12-30-unique/dimension.md).
For $u_i\in E_i$ put
$$
          p_i(u_i)=(F_{U_i}u_i,F_{V_i}u_i)\in Q^i
$$
using the two prefixes to B. These are simultaneous diagonal
choices **inside the selected charts**. They may represent
very different actual coordinates in $K$.

Fix $3-k$ affine coordinates $h(z)$ completing the equations
$D_z(p_i^0)=0$ to an invertible system for $z$. Solve
$$
         D_z(p_i(u_i))=0\quad(1\le i\le k),\qquad h(z)=w .    \tag{11}
$$
As each $Q^i$ shrinks to $p_i^0$, the systems converge
uniformly to the invertible system at the initial points.
Thus for sufficiently late choices of the $Q^i$ and $w$ in
a small closed box with nonempty interior about $h(z_0)$,
all solutions are in the joint neighborhood, in $W$,
and in the region with strict separation on the remaining
products. For $k=3$ no extra coordinates are needed.

The strict word comparisons at each synchronization step
force uniqueness inside $Q^i$, for the actual $z$ thus obtained.
The rest of $P^i$ is excluded by isolation. Hence the contacts
are exactly the $k$ points in (11), distinct by invertibility
and disjointness of the products.

## Why these are boundary points

One has to remove all the contacts at once. Individual
instability alone would be insufficient.

Fix $z$ given by (11). For small $\epsilon>0$ take the
stopping product in each $Q^i$ along the two synchronized
paths at the first word denominator with inverse square
below $\epsilon$. Its full range under $s_i D_z$ has diameter
$O(\epsilon)$, contains zero, and is separated from all values
on the remainder of $P^i$ by at least $c_i\epsilon$,
$c_i>0$. These are the
[uniform stopping comparisons](../2026-12-30-unique/boundary.md#gaps-at-many-scales-on-a-line)
with fixed initial coordinate changes. Let $M_i\ge0$ be
the maximum on this stopping product, so $M_i=O(\epsilon)$.
Use the same invertible system to choose $z'$ such that
$$
       s_iD_{z'}(p_i(u_i))=-(M_i+c_i\epsilon/2),\qquad
                         h(z')=h(z).
$$
Then $|z'-z|=O(\epsilon)$. If there were contacts for a
sequence $\epsilon\to0$, pass to a subsequence on which their
pairs belong to a single $P^i$. They must converge to the unique
pair $p_i(u_i)$ there by compactness. At those pairs the
change of $s_iD$ differs from its change at $p_i(u_i)$ by
$o(\epsilon)$, by affinity in the parameters and continuity of
the coefficients. This would give values of $s_iD_z$ strictly
in the missing interval $(M_i,M_i+c_i\epsilon)$, impossible.
So $z$ is indeed a boundary point.

## The dimension

The map from $(u_1,\ldots,u_k,w)$ to $z$ is bi-Lipschitz
for the fixed products and box chosen here. Bounded inverse
matrices and smooth coefficients give the upper estimate.
For the reverse estimate $h$ recovers $w$. At fixed $z$ the
function $u\mapsto D_z(p_i(u))$ has derivative of fixed
strict sign and magnitude bounded below on the hull of
$K_B$. Indeed both partials after the coordinate change
have the same sign, and the common $Z_B$ coordinate has
derivative bounded away from zero. Use (11) and the bounded
parameter derivatives to recover $|u_i-u_i'|\le C|z-z'|$.

Take the product of the probability measures of the
synchronized paths and normalized volume on the box. The
mass bound on a ball of radius $r$ is $O(r^{3-k+k\sigma'})$
for some $\sigma'>\sigma$ by (5) of the dimension proof.
The bi-Lipschitz map preserves this estimate, giving (10).
No assertion about dimension at larger multiplicities is
needed.
