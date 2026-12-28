# A compact set of slices with few rejected intervals

Consider a law as in the [uniform smoothing lemma](renewal.md),
with the whole image of $\mathcal C^2$ contained in the interior
of $[0,1]$ after normalization. Denote the map by
$\pi(x,y)=c+f(x)+g(y)$ and the two-arm probability by $\nu=\mu\times\mu$.
Fix $0<\zeta<2D-1$.

**Lemma.** One can stop and reject a family of dyadic intervals
with disjoint interiors in $[0,1]$ and keep a compact set $K$
of the remaining heights, with the following properties.

* $|K|\ge p_*>0$. For some $s_0<1$ and $\theta<1$ the sum of
  $|U|^{s_0}$ over all rejected dyadic intervals $U$ is at most
  $\theta$. All constants are uniform over the indicated laws.
* Every $t\in K$ is the image of a slice of dimension at least
  $2D-1-\zeta$, meaning
  $\dim_H\{(x,y)\in\mathcal C^2:\pi(x,y)=t\}\ge 2D-1-\zeta$.
* Up to endpoints, the rejected intervals at their actual levels
  give a first failure rule covering $[0,1]\setminus K$.
  In particular the complementary intervals in the hull of $K$
  have a sum of $s_0$ powers at most $\theta$.

Take dyadic cells with unique addresses away from their endpoints.
At endpoints one can instead keep both addresses in the compact
binary sequence space and take the image of the surviving paths.
All estimates below then apply to each address separately.

## An estimate for averages on cylinders

Write $P_n$ for averaging on the $2^{-n}$ grid, using the full
line and extending densities by zero. For the probability density
$p$ of $\pi_\#\nu$, (1) of the smoothing lemma gives
$$
                  \|P_n p-p\|_1\ll 2^{-\gamma n}.
$$
Indeed integrate the translation bound over differences of size
at most one grid step and divide by the step. In particular there
are $\alpha>0$ and $C$ with $\|p\|_{1+\alpha}\le C$.
To see this, for large $L$ take $L/4\le2^n\le L/2$ and use
$P_n p\le2^n$. Then $\int_{p>L}p\ll L^{-\gamma}$. Any
$0<\alpha<\gamma$ works, also uniformly for normalized restrictions
to comparable cylinders.

For $m\ge1$, $h=2^{-m}$, stop both arms at interval length $h$
as in the smoothing lemma. Write $\mathcal A_m$ for the resulting
product partition. It is nested with increasing $m$, allowing
repetitions. Use $\mathcal A_0$ for the whole space. Write
$w_A=\nu(A)$, $p_A$ for the density of the image of $\nu|_A$
(with mass $w_A$), and $p_{A,n}=P_n p_A$. Then $w_A\le h^{2D}$
and, uniformly for $n\ge m$,
$$
 \sum_{A\in\mathcal A_m}\|p_{A,n}-p_A\|_1
                      \le C 2^{-\gamma(n-m)},\qquad
 \int p_{A,n}^{1+\alpha}\le C w_A^{1+\alpha} h^{-\alpha}.       \tag{1}
$$
These are the preceding estimates after scaling by $h$ and
multiplying by $w_A$, using Jensen in the second one. The
translation argument works for any grid origin. The estimates
also hold for $m=0$. In particular the sum is over **weighted**
densities, with no loss of a factor counting the pairs of cylinders.

## Stopping tests

Define two nonnegative functions, constant on level-$n$ cells for
the first and level-$2m$ cells for the second.
$$
 E_n=\sum_{0\le m\le(n-1)/2}\ \sum_{A\in\mathcal A_m}
                         |p_{A,n}-p_{A,n-1}|,
 \qquad
 T_m=\sum_{A\in\mathcal A_m} p_{A,2m}
                  {\bf1}_{\{p_{A,2m}>w_A h^{-1-\zeta}\}} .
$$
By (1),
$$
 \|E_n\|_1\ll n\,2^{-\gamma(n-1)/2},\qquad
 \|T_m\|_1\ll \sum_A(w_A h^{-1-\zeta})^{-\alpha}
             w_A^{1+\alpha}h^{-\alpha}
          \ll 2^{-\alpha\zeta m}.
$$
Choose a fixed $0<\lambda<\min(\gamma/4,\alpha\zeta/2)$.
At a large fixed level $N$ keep just cells with $P_N p\ge1/2$.
They have total length at least a uniform $c_0>0$ independent of
$N$. Indeed the retained mass is at least $1/2$ and the
$L^{1+\alpha}$ norm is bounded. For $n>N$ let the first true inequality below
determine rejection.
$$
       E_n>2^{-\lambda n},\qquad
       T_m>2^{-\lambda m}\quad\text{if }n=2m.
$$
At each $n>N$ the total length of new rejections is bounded by
$C2^{-\lambda' n}$ for some $\lambda'>0$ by the preceding estimates.
Choose $N$ large so this costs at most $c_0/2$ in total.
We may further increase $N$ below. The compact image $K$ of
surviving paths has measure at least $p_*=c_0/2$.

The level-$N$ rejections have fixed size and total length at most
$1-c_0$. The exponential tail for later rejections gives, uniformly,
$$
 \lim_{s\uparrow1}\left(\sum_{U}|U|^s-\sum_{U}|U|\right)=0
$$
over the rejected cells. For example, the tail at $s>1-\lambda'/2$
is dominated level by level by $C2^{-\lambda'n/2}$. This gives
$s_0$ and $\theta$ as required. Each complementary component in
the hull is partitioned up to null sets by the rejected cells
in it, since their interiors are disjoint from $K$. Subadditivity
of the $s_0$ power gives the gap assertion.

## Limiting measures on an exact slice

Fix a surviving address for $t$. For each $A\in\mathcal A_m$ take
the limit $l_A$ of $p_{A,n}$ along that address. The estimates on
$E_n$ give convergence, since $n\ge2m+1$ is enough to include
this entire partition. The limits are consistent and nonnegative,
of total mass at least $1/2-\sum_{n>N}2^{-\lambda n}\ge 1/3$.
They define a finite measure on $\mathcal C^2$. For instance, take
a weak limit of $\nu$ restricted to the inverse image of the
address cell and divided by the cell length. The masses are
bounded on this address, and product cylinders are clopen on
$\mathcal C^2$. Every limit is supported on the exact level of
$\pi$, by continuity and shrinking address intervals.

For $2m>N$ the total variation on the partition has the estimate
$$
 \sum_{A\in\mathcal A_m}|l_A-p_{A,2m}|
                   \le\sum_{n>2m}2^{-\lambda n}.
$$
Discard all cylinders on this partition where
$p_{A,2m}>w_A h^{-1-\zeta}$, and also those with $l_A>2p_{A,2m}$.
Their combined limiting mass is at most
$$
             2^{-\lambda m}+3\sum_{n>2m}2^{-\lambda n}.
$$
Indeed the first group costs at most the bound on $T_m$ plus
the variation, the second at most twice the variation. Sum over
all $2m>N$, taking $N$ large enough to leave positive mass.
On every remaining product cylinder the restricted measure
is at most
$$
           2w_A h^{-1-\zeta}\le2 h^{2D-1-\zeta}.
$$
This last deletion is in the **tail space for one surviving
height**, distinct from rejection of intervals in height space.
A ball of radius $h$ meets only boundedly many stopped intervals
per arm by separation and the minimum length. Thus the restricted
measure satisfies the ball bound with exponent $2D-1-\zeta$.
The mass distribution principle proves the lemma for every
surviving height, without a further almost-everywhere exception.
