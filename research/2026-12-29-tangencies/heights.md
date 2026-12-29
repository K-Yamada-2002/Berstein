# Simultaneous approximation by strict marked fibers

Write $F_t$ for the ordered arm pairs of all words with $h_0=H=t$,
and $F_t^*$ for the pairs with $h_0=t>\sup_{j\ne 0}h_j$. In this
neighborhood the center is always 3. For either background $K$
of [the contact construction](period.md#guaranteeing-a-high-center),
all pairs we construct will in fact be in
$$
   E_t=\{(x,y): h_0=t,\ \sup_{j\ne0}h_j\le q-c_K\}
       \ \subseteq F_t^* \ \subseteq F_t ,
$$
where $c_K>0$ is fixed, and can be $1/50000$ for the nine-word
choice. The words here are ternary. In particular $E_t$ is compact
and $E_q=F_q^*=F_q=\Gamma_q$. The competitor constraint is part
of the assertion throughout. In this proof the symbol $H$ is
reserved for the supremum of heights.

## One witness and one window

Use the [return construction](pasts.md#tuning-the-displacement)
at $z_0\in\Gamma_q$, with $R\le |t_0-q|\le 2R$ and
$R/D$ small. Take the common
$$
          \epsilon\asymp(R/D)^\beta,\quad
          h=R\epsilon,\quad l=R\epsilon^2,\quad
          I=[t_0-l,t_0+l].
$$
For each of the $N\asymp\epsilon^2(D\epsilon/R)^\delta$ choices
of $X,Y$, let $f,g$ be as in (4) of the contact construction.
They take values within $O(D)$ of the respective coordinates
of $z_0$, have derivatives of opposite sign comparable in absolute
value to $h$, and second derivatives bounded by $O(h)$.
For every $t\in I$,
$$
                  \sup|3+f+g-t|+\sup|f'+g'|\ll l.              \tag{1}
$$

Choose a small constant $\alpha>0$. At each first stop $a$ of the
background at $\ell_a\le\epsilon^\alpha$, let $K_j$ be its possible
continuations. These are the vertex sets of the nine-word graph,
or $K$ itself at each block boundary in the independent block case.
Call one choice of $X,Y$ successful at $t\in I$ if
$$
 t\in P_a=3+f(F_a K_j)+g(F_a K_j)
                              \quad\text{for every stop }a.    \tag{2}
$$
Then the compact set
$$
              \{(x,y)\in K^2:3+f(x)+g(y)=t\}
$$
is within Hausdorff distance $O(\epsilon^\alpha)$ of
$\{(x,x):x\in K\}$. Indeed (1) bounds $|x-y|$ by $O(\epsilon)$
on the set, and (2) gives a point in every matched product of
stopped cylinders. Sending the two coordinates by $f,g$ gives
a subset of $E_t$ in a ball of radius $Ch$ about one of its
points. The balls from distinct choices are disjoint for small
$R/D$, by the first-coordinate separation $\gg R/\epsilon$.
Inside each ball we have, also on either arm separately,
$$
     N_r(E_t\cap B)\gg(h/r)^{s_K},\qquad
     h\epsilon^\alpha\le r\le h,\quad s_K=\dim_H K.             \tag{3}
$$
Here $N_r$ counts radius-$r$ covering balls. After pulling back
a cover, enlargements by $O(\epsilon^\alpha)$ cover the diagonal.
Use Ahlfors regularity of $K$ and the derivative lower bounds.
For a single arm the same proof pulls back just that coordinate.

## Missing heights

There are constants $\kappa>0$ and $s_0<1$ independent of the
terminal vertex with the following properties.

1. For $G$ within $\rho$ of identity in $C^1(J)$,
   $\operatorname{dist}(G K_j,K_j)\ll \rho^{1+\kappa}$.
   Use [the shrinking tube estimate (4)](../2026-12-29-diagonal/law.md#shrinking-tubes)
   with displacement scale $\rho$ and relative tolerance
   $\rho^\kappa$. Its positive main term is at least a constant
   times $\rho^\kappa$ and the error is smaller for $\kappa$
   sufficiently small.
2. After dividing the maps and interval by $h_a=h\epsilon^\alpha$,
   the complementary intervals of $P_a$ in $I$ satisfy the
   [local gap estimate](../2026-12-28-chambers/local.md) or its
   [block version (2)](../2026-12-29-zooms/copies.md#two-auxiliary-bounds).
   The two normalized derivatives are bounded above and away
   from zero in absolute value and have uniformly bounded first
   derivatives. This follows by the chain rule, the bounded
   overshoot of the stopping size and the continuant distortion
   estimate. Both background dimensions exceed $1/2$. Restoring
   scale, the sum of the $s_0$ powers is $O(l^{s_0})$.

For the first property put
$$
         G=(g\circ F_a)^{-1}(t-3-f\circ F_a),\qquad
         \rho=C l/h_a=C\epsilon^{1-\alpha}.
$$
It is defined on $J$, since (1) bounds the input error by $O(l)$,
smaller than the available margin inside $(g\circ F_a)([0,1])$.
The derivative lower bound gives the $O(l/h_a)$ value estimate.
Use $|(f\circ F_a)'+(g\circ F_a)'|\ll l\epsilon^\alpha$,
$|(g\circ F_a)''|\ll h_a$ and the derivative lower bound again
for the $C^1$ estimate. Thus
$$
          \operatorname{dist}(t,P_a)\ll l\epsilon^{(1-\alpha)\kappa}
                                                    \quad(t\in I).
$$
Without a stop the same argument gives for **every** $t\in I$
$$
          \operatorname{dist}(t,3+f(K)+g(K))\ll l\epsilon^\kappa.   \tag{4}
$$
Each height on the right-hand target set comes with a strict
witness $O(D)$ from $z_0$, and belongs to $L_3\cap M_3$ and to
the support of variation of $d$.

The maximal length of a complementary interval in $I$ for one
stop is $O(l\epsilon^{(1-\alpha)\kappa})$, even at the edges.
For $s_0<s<1$ use the second property and this length bound.
There are $O(\epsilon^{-\alpha})$ stops by separation, so for a
fixed choice of the pair $X,Y$ the unsuccessful heights in $I$
have an interval cover of $s$-cost at most
$$
             C l^s \epsilon^\omega,\qquad
             \omega=(1-\alpha)\kappa(s-s_0)-\alpha .
$$
One can use the closures of the gaps. Fix $\alpha$ so small
that $\omega>0$ at $s=1$, then $s<1$ so near one that
$2s+\omega>2$.

The **same cost bound** holds for heights where fewer than $N/2$
choices succeed. Weight each of the $N$ covers by $2/N$. At
those heights total covering weight is at least one. Replace each
interval by at most three half-open dyadic intervals of comparable
length, with the same weight. On each nested path take the first
interval where accumulated weight reaches a common random threshold
uniform on $(0,1)$. This covers every required point and keeps
each interval with probability at most its total weight.
The expected cost gives the bound, with all lengths $O(l)$.

## All marked witnesses at once

Use normalized $u\in[1,2]$ and $t=q\pm R u$. The parity choice
of $m$ is constant for a whole side with $R,D,z_0$ fixed. Cover
the annulus on that side by $O(\epsilon^{-2})$ windows $I$ as
above. Divide the covering lengths by $R$. For the fixed $z_0$
the total $s$-cost of the exceptions in the **normalized**
parameter is
$$
       O(\epsilon^{2s+\omega-2})=O((R/D)^\psi),\qquad
       \psi=\beta(2s+\omega-2)>0 .                               \tag{5}
$$
Constants and the choice of exponents are independent of $z_0$.
Use both signs, and a $D$-net in $\Gamma_q$ with $O(D^{-\delta})$
points by regularity. Take $D=R^a$ with $a>0$ small enough that
$$
                 \eta=(1-a)\psi-a\delta>0 .
$$
The union of the covers costs $O(R^\eta)$ with largest length
$O(R^{2(1-a)\beta})$. Outside this set, simultaneously at both
heights, **every** $z_0$ has the stated families within $O(D)$,
using a nearest net point. In particular
$$
        d_{\rm H}(E_t,\Gamma_q)\ll R^a,\qquad
        \sup_{z\in F_t}\operatorname{dist}(z,\Gamma_q)\ll R.      \tag{6}
$$
The second bound is unconditional by near-height proximity.
The first holds also for $F_t^*,F_t$ by the inclusions. For a
nonclosed set we take Hausdorff distance of the closures.
For $R=2^{-n}$, sum the costs to conclude that the parameters
$u$ where the conclusion fails infinitely often have Hausdorff
dimension at most $s<1$.

Given any $\nu>0$ we can first choose $K$ so $s_K>d(q)-\nu$.
The number of successful choices at **each** $z_0$ has lower
bound a constant times
$$
                   R^{-(1-a)(\delta-(2+\delta)\beta)} .
$$
Make $\beta>0$ small and then $a>0$ small so the exponent of
$1/R$ exceeds $\delta-\nu$. With $b=(1-a)\beta$, (3) then applies
at comparable scales $h\asymp R^{1+b}$ down to
$h\epsilon^\alpha\asymp R^{1+b+b\alpha}$. One can use these pure
powers in (3), changing constants and enlarging the large ball
by a bounded factor. These are estimates over a range of scales.
No dimension lower bound on each individual slice at arbitrarily
small scales is deduced from a single annulus.

## A sharp small moment

There is stronger control when averaging the distance from one
arbitrary witness, uniformly in that witness. Set
$$
          Z(u)=\min(1,\operatorname{dist}(z_0,E_{q\pm Ru})),
$$
with distance to the empty set infinite. This is measurable by
compactness of the joint closed relation restricted to the
annulus. The same holds for $F_t$ and, by a countable union of
compact threshold relations, for $F_t^*$. By (5), for some fixed
large $C,C_1$, and $C_1 R\le D\le 1$,
$$
              |\{u: Z(u)>C D\}|\ll(R/D)^\psi .
$$
Here covering length is bounded by the $s$-cost, since lengths
can be taken at most one. The same inequality holds for either
larger fiber. On the other hand $Z(u)\ge R/2$ since the sum of
the two coordinates changes by at least $R$. Integrate the tail
bound with weight $p z^{p-1}$ at level $z$, bounding probability
by one up to $CC_1 R$. For all three fibers and $0<p<\psi$,
$$
                      \int_1^2 Z(u)^p\,du\asymp R^p .            \tag{7}
$$
The cutoff at 1 only sets the value for an empty fiber. In
particular the fluctuation bound for one witness has the natural
scale even though the uniform assertion (6) loses a power.

## Conditional bound throughout a neighborhood

Suppose (H) holds for the nine-word graph. By the
[identity criterion](../2026-12-28-boundary-fibers/criterion.md#theorem),
every projectivity sufficiently close to identity sends some
point of $K_j$ back into $K_j$, uniformly at all vertices.
Apply this to $G$ above. Its $C^1$ convergence implies projective
convergence since its values at three fixed distinct points pin
down the projectivity continuously. For $R/D$ sufficiently small,
**every** pair is successful throughout its window. Use $R=|t-q|$
and $D=C_1 R$ with a sufficiently large fixed $C_1$ to conclude
that $d_{\rm H}(E_t,\Gamma_q)\ll R$ and likewise for both larger
fibers, for **all** sufficiently close $t$. All these heights
belong to $L_3\cap M_3$. This is a consequence of (H). The
unconditional estimates leave open whether there are missing
heights.

## Local dimension inside the successful contacts

In the large-dimension block choice we can also ensure that
each matched product in (2) contributes a subset of $E_t$
of Hausdorff dimension greater than $2d(q)-1-\nu$, and the
same on each coordinate. Here $\nu>0$ is fixed, and we allow
decreasing the power in (5) and (6). This is a lower bound
on actual dimensions inside the selected products in addition
to (3).

Indeed choose the independent blocks with a Bernoulli exponent
$D_0>d(q)-\nu/4$ in the [loop construction](../2026-12-28-slices/marked.md#uniform-finite-background-choices)
and with $D_0>1/2$. In the block proof of the gap estimate, at
each middle-half hit use the [compact slice lemma](../2026-12-28-slices/compact.md)
with $0<\zeta<\min(\nu/2,2D_0-1)$. Every retained point has a
slice of dimension at least $2D_0-1-\zeta$ in the actual product
by bi-Lipschitzness of all the fixed prefix maps. On a fixed
height the coordinates add to $t-3$, so projection is an
isometry. By the same contracting sum as for the gaps, the
members of the image never retained have Hausdorff dimension
at most $s_2<1$ uniformly, allowing countably many endpoints.
One can start with countably many unit intervals after division
by $h_a$ and translation. There are only countably many actual
finite prefix pairs and stops, even as $R,D$ vary, so the union
of all these exceptional heights has dimension at most $s_2$.
Choose $s$ in (5) also greater than $s_2$. For each fixed
annulus the extra exceptional parameters then have zero
$s$-measure and can be covered at arbitrarily small cost.

Consequently for the simultaneous conclusions one can ask
that each of the many small balls near **every** $z_0$ contain
such a large-dimensional family on **every** matched stop.
For the nine-word background use directly (2) of the
[local estimate](../2026-12-28-chambers/local.md) to give
the analogous bound with $2s_K-1-\nu$.
