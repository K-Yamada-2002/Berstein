# A common tangent for the two sides at 4.1

28 December 2026 UTC. Source `6646ec51b6ba8c3ea468bef340f393a33df31653`.
Proposed proof using the [single-ceiling comparison](../2026-12-28-ceiling/README.md),
the [exponential convergence of end laws](../2026-12-28-periods/README.md)
and the [verified equality chart and renewal argument](../../theory/verified/short-window-410.md).
These analytical arguments, including the preceding draft results,
require review. The proof here is distinct from a certificate of
interiority.

## Result

Let $q=41/10$ and $d(t)$ be the dimension of fractional
tails with all Perron heights at most $t$. Use
$$
       s=d(q),\qquad \delta=\dim_H D_q,\qquad P=2s-\delta,
$$
where $D_q$ denotes the set of left arms at a designated
height $q$ in $X_q$. The [finite inputs](../2026-12-28-scales/README.md)
give $0.24449384479379<\delta<0.24449384479380$ and $P>1.005$.
There are constants $C>0$, $\xi>0$, $p>1$ such that for
every fixed $T>0$,
$$
 \boxed{\quad
 \left\| r^{1-P}d'(q+r u)-C|u|^{P-1}\right\|_{L^p[-T,T]}
                  =O_T(r^\xi),\qquad r\downarrow0.\quad}       \tag{1}
$$
In particular, with the **same** positive coefficient $C$,
$$
 \begin{aligned}
 d(q+r)-d(q)&=\tfrac{C}{P}r^P+O(r^{P+\xi}),\\
 d(q)-d(q-r)&=\tfrac{C}{P}r^P+O(r^{P+\xi}).
 \end{aligned}                                                 \tag{2}
$$
No value of $C$ or numerical error exponent is asserted.
The integral estimates require no choice of a preferred
representative of $d'$ on a null set.

The argument addresses the limit proposed in
[PR 134](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/profile/README.md).
It uses its smooth stopping and parity comparison. A single
equilibrium measure at a common upper ceiling replaces the
moving periodic maximum in both the renewal argument and
the high-frequency bound. We obtain a power remainder and
a norm exponent above 1.

## Proof

1. [Replace all ceilings on a small window by one law](reduction.md).
2. [Localize the noncentral constraints](guards.md).
3. [Compare scales and signs by renewal](renewal.md).
4. [Smooth the normalized laws uniformly](smooth.md).
5. [Identify the limit, obtain the power rate and consequences](limit.md).
6. [Inputs, checks and limitations](replay.md).

This does not exclude gaps of arbitrarily small relative width.
Convergence in (1) is an integral assertion. The all-width
bounds [outside small exceptional covers](../2026-12-28-scales/README.md)
and the estimate here give different information.

## Further conclusions

* There is an [integral formula for the coefficient](coefficient.md)
  using only the end law at $q$, the equilibrium normalization
  and the transfer operator of the equality graph.
* The convergence holds also [pointwise with all increments](limit.md#3-all-increments-at-most-base-points)
  outside exceptional covers of $[-1,1]$ of cost $O(r^\kappa)$
  in Hausdorff content of some exponent below 1. There
  $d'(q+ru)$ exists, and both the normalized derivative and
  the averages over **every** interval from $u$ to another
  point of $[-1,1]$ differ from their limiting counterparts
  by $O(r^\kappa)$. The exceptional sets can vary with $r$.
