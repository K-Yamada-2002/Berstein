# The full marked fiber and two-sided variation at 4.3

28 December 2026 UTC. Base `96e826cc296411eebe0c771b4cea0ce3a6f2d364`.
This scoped result has been independently audited. It uses the
[earlier rational arm computation](../2026-12-25-fiber-430/README.md)
and establishes a regular presentation **with all the height constraints**
at this rational.

Let $X_t$ be the classical two-sided shift with every Perron
height $h_i$ at most $t$. Write $d(t)$ for the dimension of its
one-sided fractional tails. For $q=43/10$ let
$$
 D_q=\{(x,y):h_0=a_0+x+y=q,\ H=\sup_i h_i=q\},
 \qquad \delta=\dim_H D_q,\qquad s=d(q).
$$
Here $x,y$ are the fractional tails outwards from the marked digit.
The exponents are for the unconstrained classical alphabet. The
equation and height bounds force $a_0=3$ and all digits ternary.

## Results

1. The fiber is Ahlfors regular. Every witness in it has every
   competing height below $4.29999$, uniformly. Mixing the left
   and right arms from **any** two such witnesses preserves that
   bound at all noncentral sites. Every marked witness with
   $|h_0-q|\le r$ and $H\le q+r$ is within $O(r)$ in both arms
   of a common exact witness.
2. The exact finite inequalities below hold.
   $$
   \begin{aligned}
    0.316859440881258&<\delta<0.316859440881259,\\
    0.68258142&<s<0.68258398,\\
    1.048303399118741&<P=2s-\delta<1.048308519118742.
   \end{aligned}
   $$
3. The two increments $d(q+r)-d(q)$ and $d(q)-d(q-r)$
   are both comparable to $r^P$ as $r\downarrow0$. In particular
   **$d'(4.3)=0$** even though $d$ increases on both sides.
## Proof and checks

* [Exact reconstruction and geometric consequences](fiber.md).
* [Pressure inequalities and two independent residual calculations](bounds.md).
* [Two-sided increment bounds](increments.md), which can use
  the previously reviewed word and insertion estimates alone.
* [Commands and limits](replay.md).
* [Independent scoped audit](audit.md).

These results establish neither the identical leading coefficient on the two sides nor the density/exceptions profile. Those are separate analytical proposals, excluded from this audited scope. There is no new interval inclusion here.
