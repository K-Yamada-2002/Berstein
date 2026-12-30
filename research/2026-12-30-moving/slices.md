# A positive fraction of parameter cubes gives large exact slices

## Block systems

Use two finite continued fraction systems $K_1,K_2$. Within each
system the letters are distinct positive digit words of a common
even length. Let $\mu_i$ be Bernoulli measures with all probabilities
positive, with at least two letters, and
$$
       p_w\le (\min_{[0,1]} F_w')^{D_i},\qquad
       D_i>0,\qquad D_1+D_2>1.                                  \tag{2}
$$
Here $F_w$ composes $F_a(x)=1/(a+x)$ in reading order.
Systems need not coincide or even use the same alphabet.
All exponents and estimates below refer to fixed systems.
We allow fixed smooth coordinate changes on the digit sets,
with derivatives bounded above and away from zero.

## Smoothing, including two different systems

For independent $x_i\sim\mu_i$ and $C^2$ functions $f_i$ of one
variable with absolute derivatives bounded above and away from
zero and bounded second derivatives, the law of $f_1(x_1)+f_2(x_2)$
has a density $p$ with
$$
             \|p(\cdot+u)-p\|_1\ll |u|^\gamma                    \tag{3}
$$
for some $\gamma>0$. All constants are uniform under the indicated
bounds and translations.

Here are the changes to the [renewal proof](../2026-12-28-slices/renewal.md).
Apply the renewal estimate there to the **first** system, with
the nonconjugacy check by two distinct reversed periodic words
and the same fixed grouping. Its external input is
[Algom, Rodriguez Hertz and Wang, Claim 2.1 and Theorem 3.1](https://arxiv.org/pdf/2306.01275v2#page=33),
using the mixed norm in the linked proof. Neither the
nonconjugacy check nor renewal requires $D_1>1/2$.
The second system enters by conditioning on its cylinders of size
$\delta^2$ and retaining its independent Bernoulli tail in the
term $Y_b$ in that proof. Both laws still have uniform Frostman
bounds, with their own exponents, after their respective cylinder
normalizations. Thus at the last frequency $T=e^{\beta k}$ the
averaged **squared** norm bound there becomes
$$
 C\left(T^{-2}+
 T^{-D_1}\int_{|\xi|\asymp T}|\widehat\nu_2(\xi)|^2\,d\xi\right)
 \ll T^{-2}+T^{1-D_1-D_2}.
$$
The first factor uses the slope average of the first measure.
The exponent is negative, so the same choice of a small $\beta$
and summation of the frequency cutoffs proves (3).

This also holds for $f(x_1,x_2)$ with bounded $C^2$ norm and
both first partials bounded away from zero. In fact let $\rho_a$
be a smooth probability kernel at scale $a<1$. Condition both
arms at cylinder size $h=a^{3/4}$, always stopping at first
passage below the threshold using lengths on $[0,1]$.
Replace $f$ on each rectangle by its affine Taylor polynomial
with error $O(h^2)$. In comparing convolutions at $a$ and $a/2$
the replacement costs $O(h^2/a)$ in $L^1$. For the affine
law, after normalization by $h$ use (3) to bound the difference
by $O((a/h)^\gamma)$. The two cylinder maps after normalization
satisfy the required bounds by continued fraction distortion.
Average over rectangles with their true weights. The resulting
power bound makes the dyadic convolutions Cauchy in $L^1$.
A translation of the smoothed law costs $O(|u|/a)$, so (3)
follows with a possibly smaller exponent. The same proof applies
uniformly to the rescaled conditional laws, since the normalized
functions have the same derivative bounds by the chain rule.

## A parameter version

Take $m\ge1$ and write $(t,z)\in [0,1]\times[0,1]^{m-1}$,
with no extra coordinates when $m=1$. Suppose $t=f(x_1,x_2,z)$
lies in the unit interval on the two block systems and a fixed
subcube $Z$ in the remaining coordinates. Require the same
$C^2$ bounds including the other variables and the two lower
bounds in the $x_i$ directions. Require $|Z|$ bounded below.
All domains can be closed, with extensions to neighborhoods.
For any $0<\zeta<D_1+D_2-1$ there exist $s<m$ and $\theta<1$
such that the parameters where
$$
 \dim_H\{(x_1,x_2)\in K_1\times K_2:f(x_1,x_2,z)=t\}
                    <D_1+D_2-1-\zeta                            \tag{4}
$$
are covered by dyadic subcubes with disjoint interiors, whose
side lengths have $s$-power sum at most $\theta$. These constants
are uniform for fixed bounds, including the size of $Z$. The
part with $z$ outside $Z$ can be included among the rejected cubes,
meaning all parameters there are covered by the same rule.

Use independent normalized Lebesgue measure for $z$ in $Z$.
For a stopped pair $A$ at size $h=2^{-j}$ with weight $w_A$,
write $p_A$ for the density of the image of the restricted law by
$(x_1,x_2,z)\mapsto(f(x_1,x_2,z),z)$, of mass $w_A$.
The starting partition $j=0$ has just the entire pair.
Write $P_n$ for dyadic averaging over $m$-cubes at size $2^{-n}$.
For $n\ge j$ and some $\alpha,\delta>0$,
$$
 \|P_n p_A-p_A\|_1\ll w_A\,2^{-\delta(n-j)},\qquad
 \int p_A^{1+\alpha}\ll w_A^{1+\alpha} h^{-\alpha}.               \tag{5}
$$
Indeed at fixed $z$, (3) holds conditionally in $t$ after scaling
by $h$. Uniform $L^{1+\alpha}$ after that scaling follows by
dyadic averaging at density threshold $L$: averaging at cell
length between $2/L$ and $4/L$ gives density at most $L/2$
and $L^1$ error $O(L^{-\gamma})$, so integrate the tail with
$\alpha<\gamma$. This proves the second estimate by integration
in $z$. For a shift of size $a\le h$ in $z$, the boundary costs
$O(a)$ in probability and the underlying $t$ changes by $O(a)$.
Smooth in $t$ at width $\sqrt{ah}$ before comparing the two
laws, costing $O((a/h)^{\gamma/2})$ by (3). The change in the
smoothed law costs $O((a/h)^{1/2})$. This and the translation
estimate in $t$ give the first part of (5) by averaging differences.

For completeness, use the following version of the
[compact slice argument](../2026-12-28-slices/compact.md).
Put $p_{A,n}=P_n p_A$, write $p$ for the total density and set
$$
 \begin{aligned}
 E_n&=\sum_{0\le j<n/2}\sum_{A\text{ at }j}
                         |p_{A,n}-p_{A,n-1}|,\\
 T_j&=\sum_{A\text{ at }j}p_{A,2j}
              {\bf1}_{p_{A,2j}>w_A h^{-1-\zeta}}.
 \end{aligned}
$$
By (5), $\|E_n\|_1\ll n2^{-\delta(n-1)/2}$ and
$\|T_j\|_1\ll 2^{-\alpha\zeta j}$, also using Jensen.
At a fixed sufficiently large level $N$, reject cubes with
$P_Np<1/2$. A uniform positive volume remains by the second
estimate of (5) with $h=1$. Subsequently reject at first
$E_n>2^{-\lambda n}$, or $T_j>2^{-\lambda j}$ for $n=2j$,
with $0<\lambda<\min(\delta/4,\alpha\zeta/2)$.
The volume lost at each later level decays exponentially.
Choose $N$ large so the total rejected volume is bounded away
from 1. The exponential tail then gives the stated $s,\theta$
by taking $s$ close enough to $m$ from below.

For a surviving nested address take the limiting masses $l_A$
of $p_{A,n}$ there. They exist by $E_n$ and have total mass at
least $1/3$ for $N$ large. They give a measure on the exact
fiber. Indeed condition on each shrinking cube, dividing by its
volume, then use a weak limit, continuity of $f$, and cylinders
clopen in the compact tail spaces. At each $2j>N$ the variation
from $p_{A,2j}$ summed over that partition is at most
$\sum_{n>2j}2^{-\lambda n}$. Discard the cylinders counted in
$T_j$ and those with $l_A>2p_{A,2j}$. Their limiting mass costs
at most $2^{-\lambda j}+3\sum_{n>2j}2^{-\lambda n}$. Taking $N$
large leaves positive mass even after all such deletions.
On the rest each stopped cylinder pair has mass bounded by
$2w_A h^{-1-\zeta}\le2h^{D_1+D_2-1-\zeta}$ by (2).
Only boundedly many pairs meet a ball of radius $h$, proving the
dimension lower bound. At boundaries take any nested address.
Every point without a surviving address is in a rejected closed
cube. This proves the covering assertion for all parameters.
