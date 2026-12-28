# Arbitrary pruning still has to lose dimension

Fix a finite strongly connected deterministic graph $G$ with
labels in $1,2,3$, branching at some vertex. Let $K_i$ be the
Cantor set of ternary continued fractions read from vertex $i$.
Write $C=C(3)$.

**Claim.** There are $N=N(G)\ge1$ and $\eta=\eta(G)>0$ with the
following property. Suppose $E\subset C$ and $H\subset K_i$ are
Cantor sets and $\phi(E),\psi(H)$ admit a tree of the
[specified type](README.md) even with $k=1.02$, where both maps
are $C^1$ diffeomorphisms on their hulls. Then

* at every sufficiently deep prefix meeting $H$, some legal
  length-$N$ continuation is absent from $H$,
* $\dim_{\rm A} H\le \dim_H K_i-\eta$, where $\dim_{\rm A}$ is
  Assouad dimension and $\dim_H$ denotes Hausdorff dimension.

The same dimension bound holds after $\psi$. Prefix depth can
depend on the example, while $N,\eta$ need only the graph.
Taking the full graph gives the conclusion on **both sides**.
This is a necessary condition for hypothetical success, regardless
of whether the pruned sets have finite presentations.

## A missing word in every sufficiently deep cylinder

Suppose there were no uniform $N$. For each $j$ take a purported
success and an arbitrarily deep supported prefix $u_j$ realizing
all legal length-$j$ continuations. For each fixed example we
are free to choose this depth as large as needed. Pass to a
subsequence with common terminal vertex $v$ and
$r_{u_j}\to r\in[0,1]$, using the notation in
[the scale argument](ternary.md). Normalize the second coordinate
at this cylinder by translation, orientation and division by
$$
       d_j=|\psi_j'(x_j)|\ell_{u_j},
$$
where $x_j$ is any original point of $H_j$ there. Take the
prefix so deep that the derivative ratio on the cylinder hull
is at most $1+1/j$, and $d_j$ is below the small-scale threshold
in (2) for $\phi_j(E_j)$. The translation can be chosen by
matching the point at $x_j$ with its $P_{r_{u_j}}$ tail.
The resulting normalized part of $H_j$ converges in Hausdorff
distance to $P_r(K_v)$. Every allowed length-$j$ cylinder is
represented, the maximum remaining uncertainty tends uniformly
to zero by the Fibonacci lower bound for denominators, and the
relative derivative error vanishes.

Exterior points are at original distance at least
$.05\ell_{u_j}/4$ before the change of coordinate by the
first-divergence estimate. We may take $u_j$ so deep that for
all points of the original hull within $2\ell_{u_j}$ of $x_j$
the absolute derivative ratio to that at $x_j$ is between
$.99$ and $1.01$. Integrating just the initial segment of
length $.05\ell_{u_j}/4$ from a cylinder point toward any
exterior point proves a uniform normalized exterior separation
$>.01$.

Apply the finite-graph part of [the scale argument](ternary.md)
to $P_r(K_v)$. Fix $0<s<.005$ small enough for its conclusion
throughout $[.01s,s]$. For **every** $t$ in this compact interval,
a portion of diameter $<.96t$ and separation $>1.02t$ transfers
to a portion of diameter $<.97t$ and separation $>t$ for all
large $j$. Indeed for Hausdorff error $<.004\cdot.01s$ take the
points near the chosen portion. They are nonempty, while all
others lie near the complement. The diameter and separation
errors cost at most twice the Hausdorff error. The exterior
separation above suffices. Apply (2) to the first side at scale
$s d_j$. The matching $t d_j$ contradicts the scale test since
$1.02\cdot .97<1$. This proves uniform existence of $N$.

## Dimension details

Here is an elementary justification of the dimension implication.
For any concatenation
$$
   \ell_u\ell_w/4\le\ell_{uw}\le\ell_u\ell_w,
   \qquad 16^{-|u|}\le\ell_u,\qquad
   \max_{|u|=n}\ell_u\le F_{n+1}^{-2}
$$
with Fibonacci numbers $F_1=F_2=1$. These follow from matrix
multiplication, $q_{ud}/q_u=d+r_u$, and the continuant
recurrence.

For $s\ge0$ let $Z_i(n,s)$ be the sum of $\ell_u^s$ over
length-$n$ paths from $i$, and $Z(n,s)$ the maximum over $i$.
$Z$ is submultiplicative. Every $Z_i(n,s)$ is at least
$c_s Z(n,s)$ with a positive constant independent of $n$:
prepend a fixed bounded connecting path to a maximizing vertex,
then bound the resulting longer sum from above by
$Z_i(n,s)$ times a bounded suffix sum. Thus
$Z(n+m,s)\ge4^{-s}c_s Z(n,s)Z(m,s)$.
It follows by iteration and subadditivity that
$Z_i(n,s)\asymp_s \exp(nP(s))$, with
$P(s)=\lim n^{-1}\log Z(n,s)$. The length bounds give continuity,
strict decrease and negativity for large $s$. Positive entropy
at $s=0$ follows from two returns with different first digits,
repeated to equal length. Let $\delta$ be the unique zero.

At $s=\delta$ the length-$n$ sums are bounded above and below.
Normalizing the finite weights $\ell_u^\delta$, extending by
arbitrary tails, and taking a subsequential limit on paths gives
a measure $\mu_i$ with
$$
              C_0^{-1}\ell_u^\delta\le\mu_i([u])
                         \le C_0\ell_u^\delta
$$
for every cylinder, by concatenation and the uniform suffix
bounds. Here $C_0$ is uniform over starting vertices. Stop a path
at the first prefix with $\ell_u\le R$. Its scale lies in
$(R/16,R]$. Distinct stopping cylinders are separated by at
least $.05 R/4$, using their common proper prefix. A radius-$R$
ball therefore meets a bounded number of them, giving the mass
bound $O(R^\delta)$ and Hausdorff dimension at least $\delta$.
The level sums give the reverse inequality.

A missing length-$N$ continuation removes at least the fraction
$\theta=C_0^{-2}16^{-N\delta}>0$ of a parent's measure. Discard
any finite initial levels needed. In the supported tree the
total measure surviving $m$ such steps within $[u]$ is at most
$(1-\theta)^m\mu_i([u])$. Stop below $u$ at first scale $\le r$
with $0<r<\ell_u$. Each stopping path has taken at least
$\log(\ell_u/r)/\log 16$ digits. Its stopping cylinder has mass
at least $C_0^{-1}(r/16)^\delta$. Therefore the number of these
cylinders needed to cover $H$ within $[u]$ is at most
$$
  C_1(\ell_u/r)^\delta
     (1-\theta)^{\lfloor\log(\ell_u/r)/(N\log 16)\rfloor}
  \le C_2(\ell_u/r)^{\delta-\eta}
$$
for $0<\eta<\min(\delta,-\log(1-\theta)/(N\log16))$.
The finitely many initial levels only change the constant.
Cover a radius-$R$ ball by the bounded number of relevant
stopping cylinders at scale $R$ and apply this estimate,
using one cover interval if $\ell_u\le r$. This is the claimed
Assouad bound. A bi-Lipschitz coordinate change only modifies
covering constants. $\square$
