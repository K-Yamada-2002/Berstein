# Near-diagonal statistics and the number of gaps needed to displace a set

Use the [graph notation and conformal measures](operator.md).
At each vertex $j$ take
$$
 \Omega_j=\{(x,y)\in K_j^2:x<y,\quad
                   \text{the first edges differ}\}.
$$
The difference $b_0=y-x$ on these sets is bounded below by a
positive constant by the gaps of the prefix codes. Put
$$
 C_*=\frac1{\chi}\sum_j\int_{\Omega_j}
          H_{2,j}(x,y)(y-x)^{-d}\,dm_j(x)dm_j(y).
$$
This constant is strictly positive and finite. There is no factor
of two in it. We use a two-sided density on the line.

## Limit with a power error

Write $K=K_i$, $\mu=m_i$. For all Lipschitz tests $\varphi$
supported in $|v|\le C$ we have, for some $\xi>0$,
$$
 \begin{aligned}
 R^{-d}\int_{K^2}\varphi(X,(Y-X)/R)\,d\mu(X)d\mu(Y)
   &=C_*\int_{K}\int_{\mathbb R}
           \varphi(z,v)|v|^{d-1}\,dv\,d\mu(z)\\
   &\quad+ O_C(R^\xi\|\varphi\|_{\rm Lip}).
                                                        \tag{3}
 \end{aligned}
$$
Here $0<R<1$, and the norm includes the sup norm. The exponents
are existence statements. We do not have useful numerical values
for the transfer strip or $\xi$.

First suppose $1/2\le|v|\le2$ on the support. Partition the
off-diagonal pairs by their maximal common prefix $U:i\to j$,
including the empty prefix. The omitted diagonal has zero mass.
Use $(x,y)\in\Omega_j$ at the end and include both orderings.
Both orders have density $k_U(x,y)^{2d}$ against $m_j^2$ by
conformality. In **both** tests use $F_U(x)$ as first argument.
This costs $O(R\|\varphi\|_{\rm Lip})$ in the normalized integral
by Ahlfors regularity, since the endpoints differ by $O(R)$.
After this replacement the two signs take care of either parity
of $U$.

Set $L=-\log R$. Since $R^{-d}k_U^{2d}=k_U^d e^{-d(t_U-L)}$,
apply (2) in [the operator proof](operator.md#the-two-argument-operator)
with
$$
 \Phi_i(Z,W,u)=e^{-du}\sum_{\pm}\varphi(Z,\pm b_0e^{-u}).
$$
The support in $u$ is uniformly compact. For a smooth test,
changing variable on the two half-lines gives the asserted density
with weight $b_0^{-d}$. All bounds are uniform in the terminal pair.
For general Lipschitz tests extend to the plane with bounded norm
and mollify at scale $R^\alpha$, preserving support in a fixed
enlargement away from zero. The two integral errors are
$O(R^\alpha\|\varphi\|_{\rm Lip})$ by regularity, while the norm
in (2) is $O(R^{-\alpha(N+1)}\|\varphi\|_{\rm Lip})$.
Choose $\alpha>0$ sufficiently small.

Finally take a smooth partition of unity away from zero by rescaled
annuli of the above type, with dyadic factors $\lambda$ bounded
above in terms of $C$. Apply the annular argument at scale
$R\lambda$ to $\varphi(z,\lambda v)$ times the annular cutoff.
The test norms stay bounded by $O_C(\|\varphi\|_{\rm Lip})$.
Both the results and errors are summed with weights $\lambda^d$.
This proves (3).

One may also take finitely many **disjoint** compact pieces
$F_A K_i$ with a fixed entrance map for each piece, and set
$\mu=\sum_A(F_A)_*(|F_A'|^d m_i)$. Here the maps can be any
fixed smooth diffeomorphisms on the working interval onto their
images. No separate probability normalization is made. Different
pieces do not interact for small $R$. On a single piece one may
replace the second derivative weight $|F_A'(Y)|^d$ by
$|F_A'(X)|^d$ and use $F_A'(X)(Y-X)/R$ in the test, with total
error $O(R\|\varphi\|_{\rm Lip})$ by Taylor's formula and regularity.
In (3) the change of scale contributes $|F_A'|^{-d}$, leaving
exactly the desired density against $\mu$, with the same $C_*$.

## Shrinking tubes

Uniformly for $g(x)=x+R a(x)$, $\|a\|_{\rm Lip}\le C$ on $J$
(or on a fixed interval containing the pieces), and $0<h\le 3$,
$$
 \begin{aligned}
 R^{-d}\mu^2\{|Y-g(X)|\le Rh\}
  &= C_*\int\int_{a(z)-h}^{a(z)+h}
                         |v|^{d-1}\,dv\,d\mu(z)+O_C(R^\zeta),
                                                     \tag{4}\\
 \int\int_{a(z)-h}^{a(z)+h}|v|^{d-1}\,dv\,d\mu(z)
  &\asymp h B(a,h),\qquad
 B(a,h)=\int (|a(z)|+h)^{d-1}\,d\mu(z).
 \end{aligned}
$$
Indeed sandwich the strip indicator by Lipschitz ramps of width
$\sigma$ with norm $O_C(1/\sigma)$. The limiting boundary layers
have mass $O_C(\sigma^d)$ uniformly, even across zero. Take
$\sigma=R^{\xi/(1+d)}$, giving $\zeta=d\xi/(1+d)$. The comparison
follows by splitting at $|a(z)|=2h$.
Fix
$$
                0<\kappa<\zeta .
$$
The main term dominates uniformly for $c_0 R^\kappa\le h\le3$
with any fixed $c_0>0$, since $B(a,h)$ is bounded below.
In particular there exist $X,Y\in K$ with $|g(X)-Y|\le R^{1+\kappa}$
for all sufficiently small $R$. This also works with any fixed
positive prefactor in the error tolerance.

Let $N_\epsilon$ count balls of radius $\epsilon$ needed to cover
a set. For $\epsilon=Rh$ with $c_0R^\kappa\le h\le1$ we have
$$
 N_\epsilon\{X\in K:\operatorname{dist}(g(X),K)\le\epsilon\}
           \asymp R^{-d}h^{1-2d} B(a,h).                \tag{5}
$$
For the lower bound cover these first coordinates. Over each
ball the pair mass is $O(\epsilon^{2d})$ by the uniform Lipschitz
bound. For the upper bound take a maximal $\epsilon$-separated set
of first coordinates and one corresponding second coordinate per
point. Disjoint product balls of radius $\epsilon/4$ around the
pairs have mass $\gg\epsilon^{2d}$ each and lie in the doubled
tube for small $R$. Use (4) at both widths. The same estimate
holds for pair covering numbers and for second coordinates,
using the uniform inverse Lipschitz bound.

## The critical dimension for a double zero

If $|a|$ is bounded below on $K$, the factor $B(a,h)$ is uniformly
comparable to 1. For a projectivity close to identity take
$$
  g(x)=(A x+B_0)/(1+D x),\qquad
  R=\max(|A-1|,|B_0|,|D|)>0 .
$$
Then $a(x)=P(x)/(1+Dx)$ with $P$ of degree at most two and
maximum absolute coefficient 1. Uniformly we have
$\mu\{|a|\le u\}\ll u^{d/2}$ for $0<u\le1$. Indeed three points
in that sublevel set mutually separated by $M\sqrt u$ would
contradict coefficient normalization by quadratic interpolation
for large fixed $M$. Use regularity on the two covering intervals.
Dyadically summing at scales above $h$ now gives
$$
 B(a,h)\ll
 \begin{cases}
 h^{3d/2-1} & d<2/3,\\
 1+\log(1/h)& d=2/3,\\
 1 & d>2/3 .
 \end{cases}                                             \tag{6}
$$
These bounds are sharp over all such projectivities. Fix
$x_0\in K$ and take
$g(x)=x+\lambda(x-x_0)^2/(1-\lambda(x-x_0))$ for small $\lambda>0$.
Then $R\asymp\lambda$ and $|a(x)|\asymp|x-x_0|^2$.
A ball of radius $\sqrt h$ gives the power lower bound, and the
critical logarithm follows from annuli $r/M\le|x-x_0|\le r$
of mass $\gg r^d$ with $M$ large fixed, down to $\sqrt h$.
This particular sharpness test has a fixed point in $K$.

## A necessary cost for disjoint projectivities

If $g(K)\cap K=\varnothing$, let $G(g)$ be the number of components
of $\mathbb R\setminus K$ hit by $g(K)$, including exterior
components. This is finite by positive distance and compactness.
On each such component points of $g(K)$ within $\epsilon$ of $K$
lie in at most two intervals of length $\epsilon$, at its finite
ends. Thus (5) implies
$$
     G(g)\gg R^{-d-\kappa(2d-1)} B(a,R^\kappa)
        \gg R^{-d-\kappa(2d-1)} .                         \tag{7}
$$
In particular for $d>1/2$ the normalized number $R^dG(g)$
would have to diverge at a power rate along any displacing
sequence approaching identity. Moreover every gap counted
from the tube is at least twice the actual clearance, so
$G(g)\ll \operatorname{dist}(g(K),K)^{-d}$ by regularity
and separation of left endpoints of large bounded gaps.
The estimate (7) applies as well to any decomposition assigning
the image of each part to a single gap. It gives no upper bound
on how many parts may be used in a displacing construction.
