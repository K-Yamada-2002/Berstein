# Moving the slopes at every scale

Use the family $P_p=T_{u,v}(C,C)$ of the [classification](README.md)
with $p=(u,v)$, allowing both signs of $u$. Work on a compact
parameter rectangle $B$ where the two partial derivatives are
strictly positive, for example the full rectangle in that result.
Use the maximum norm. Put
$$
 \Omega=\{(p,z)\in B\times\mathbb R:z\notin P_p\}.
$$
The statements below use the exponent $s$ of the [local estimate](local.md)
and are independent of the cutoff $10^{-4}$. For applying that
estimate on the whole square after normalization, replace $xy$
only outside the unit square by $\chi(x)\chi(y)$. Choose smooth
$\chi$ equal to the identity on $[0,1]$, valued in
$[-\eta,1+\eta]$ with $0\le\chi'\le1$. The strict derivative
bounds persist for small $\eta$ by compactness. Now compose with
the two normalizing Möbius maps, whose derivatives are positive.

## The components

Every connected component of $\Omega$ is given by finitely
many strict affine inequalities, relative to $B\times\mathbb R$.
For an interior gap between the minimum and maximum heights the
component has the form
$$
             L(p)<z<U(p),\qquad
       L=\max_i T_p(x_i,y_i),\quad U=\min_j T_p(x'_j,y'_j).
$$
The pairs are fixed endpoints of products of cylinders, hence
have eventually periodic digits before normalization. The
projection of this component to $B$ is the relatively open
convex set $U-L>0$ and its gap length is a concave piecewise
affine function there. At the outer two components use just
one inequality.

Indeed the signs of $z-T_p(x,y)$ on the entire product are
constant along any connected component. At a chosen point
outside the images, positive distance and uniform continuity
give a **finite** partition of the product into pairs of
cylinders with just one sign per pair. To maintain these signs,
strict monotonicity reduces each inequality to the appropriate
corner. Conversely the resulting region is convex, hence in
the same component. This argument covers the full component
even if its gap length tends to zero. In particular there are
only countably many components and each vertical gap at fixed
$p$ belongs to exactly one of them.

Write $\Delta_p(z)$ for the length of the gap containing $z$
when $z\notin P_p$, possibly infinite. For any box of side
$R\le1$, the number of different components meeting that box at
some $(p,z)$ with $\Delta_p(z)\ge r$, $0<r\le R$, is
$$
                         O((R/r)^{2+s}).                       \tag{1}
$$
To see this, choose one such point for each component.
The gap contains an interval of length $r/2$ within $2r$ of
$z$, with distance at least $r/8$ from either endpoint.
All values $T_p(x,y)$ vary at most $2\|p-p'\|$ so the chosen
interval stays in the same component for $\|p-p'\|\le r/32$
in $B$. These parameters have area at least $c_B r^2$.
Integrate over the enlarged parameter box of area $O(R^2)$.
At each parameter the [sum of gap powers](local.md#statement)
on the enlarged height window counts at most $O((R/r)^s)$ such
intervals in different components. Here and below one can split
a window of length $O(R)$ into boundedly many intervals of
length at most 1. This proves (1). Also the volume in the box
of points of $\Omega$ at distance at most $r$ from its complement
is $O(R^3(r/R)^{1-s})$ by the same Lipschitz estimate and
[(3)](local.md#local-stability-in-measure), measuring distance
relative to $B\times\mathbb R$.

## A uniform statement from each fixed slope

Fix **any** $p\in B$ and an interval $I$ of length $0<R\le1$.
For $0<r\le R$ put $\rho=r(r/R)^\kappa$, where
$$
     0<\kappa<\frac{1-s}{2+s},\qquad
     \sigma=s+(2+s)\kappa<1.
$$
At most $O((R/r)^\sigma)$ mesh-$r$ cells meet the following
exceptional set of base heights
$$
 \{t\in P_p\cap I:\ \exists p'\in B,\ \exists z,\quad
    \|p'-p\|\le r,\quad |z-t|\le r,\quad
                 \operatorname{dist}(z,P_{p'})>\rho\}.         \tag{2}
$$
In particular the exception is small for every initial slope,
even if it is a symmetry direction.

Take a net of $O((r/\rho)^2)$ parameters in $B$ within $2r$ of
$p$ with covering radius $\rho/8$ on the required parameter
ball. At the net point $\hat p$ corresponding to (2), $z$ is
at distance at least $\rho/2$ from $P_{\hat p}$, but also at
distance at most $5r$ since $t\in P_p$. Thus the relevant gap
in an $8r$ enlargement of $I$ has length at least $\rho/2$,
and $t$ is within $6r$ of an endpoint of that gap. Even an
arbitrarily long gap costs only boundedly many cells.
By the local bound the total number of cells is
$$
              O((r/\rho)^2 (R/\rho)^s)=O((R/r)^\sigma).
$$
This is smaller than a count of all possible base cells by
a power. The argument works for any Lipschitz family of the
maps in [local.md](local.md) with $m$ real parameters, replacing
$2+s$ by $m+s$. The polyhedral description is specific to the
affine dependence and monotone coordinates.

Consequently, for every fixed parameter, outside a subset of
its image of Hausdorff dimension at most $\sigma$, at **every**
sufficiently small scale, simultaneously for all
$\|p'-p\|\le r$,
$$
 \begin{aligned}
 \sup_{|z-t|\le r}\operatorname{dist}(z,P_{p'})&=O(r^{1+\kappa}),\\
             |[t-r,t+r]\setminus P_{p'}|&=O(r^{1+\kappa(1-s)}).
 \end{aligned}                                                 \tag{3}
$$
Use unit intervals in (2), take a dyadic limsup and round radii
up. Apply (3) of the local estimate in the height interval for
the second conclusion. Counting the exceptional cells in (2)
also gives an upper box bound $\le\sigma$ on any set failing at
all sufficiently fine scales with **one common** starting scale.

The same two bounds in (3) hold for the physical family
in [physical.md](physical.md), using **three** parameters and
$0<\kappa<(1-s)/(3+s)$, with $\sigma=s+(3+s)\kappa$ and
the corresponding uniform local exponent. These assertions
bound the size of missing intervals. They allow arbitrarily
many very small ones to approach any height. In particular
they do not prove the [common-interval condition](../2026-12-21-transfer/README.md#1-検査対象).
