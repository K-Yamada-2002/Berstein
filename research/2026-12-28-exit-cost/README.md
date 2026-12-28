# How much growth can paths without safe exits contribute?

28 December 2026 UTC. Base `54606925a9691c0978ba00f60bc0844a90ebbb32`.
Analytical proposal, using the [rational dimension](../2026-12-28-rational-dimension/README.md)
and [growth](../2026-12-28-rational-growth/README.md) arguments.
Fix a rational $q\in(4.082,4.52173)$. Use all digits, hence at most
four in a sufficiently small neighborhood. Write
$$
 h_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots],
 \quad H=\sup_i h_i,\quad X_t=\{H\le t\}.
$$
Let $s=d(q)$ be the dimension of the fractional tails of $X_q$.
Let $\delta$ be the Hausdorff dimension of all pairs of fractional
arms at a mark with $h_0=H=q$, and $\delta_2$ the supremum of the
dimensions of [finite families with exits](../2026-12-28-rational-growth/families.md#1-definition).
Use zero in the empty cases. Equivalently $\delta_2$ measures
the [part approximable by words eventually all 2](../2026-12-28-rational-growth/padded.md)
with a uniform strict margin off the mark. We have
$0\le\delta_2\le\delta\le s$.

## Result

Set $D=\max(\delta_2,\delta/2)$. For all $\epsilon>0$,
$$
 d(q+r)-d(q-r)
 \ \ll\ \omega_{q+r}\{h_0>q-r\}
 \ \ll_\epsilon\ r^{2s-D-\epsilon}
 \qquad(r\downarrow0).                                      \tag{1}
$$
Here $\omega_t$ is the [equilibrium state at the dimension](../2026-12-28-periods/limits.md#1-the-equilibrium-state).
The first inequality is [the ceiling test](../2026-12-28-ceiling/comparison.md#3-exact-positivity).
The previous second bound used $\delta$ in place of $D$.
The gain concerns the case $\delta_2<\delta$, whether or not
such a rational occurs in the conjectured interval.

In particular, if $0<\delta_2$ and $\delta\le2\delta_2$, then
$$
 d(q+r)-d(q)=r^{2s-\delta_2+o(1)},\qquad
 d(q)-d(q-r)=r^{2s-\delta_2+o(1)} .
$$
Use the [two lower bounds](../2026-12-28-rational-growth/README.md)
and (1). We also get $d'(q)=0$ whenever $D<2s-1$.
These assertions concern the variation of $d$.
Small growth and even a zero derivative are compatible with
strict increase in a neighborhood. No new interval inclusion
follows here.

## Argument

1. [From equilibrium mass to finite samples](samples.md).
   Two remote extensions can be replaced by strings of twos
   while retaining the central approximation and strict margins.
   Any near equality whose effect extends beyond the stopping
   scale requires extra concentration in a free tail.
2. [Lengths of intervals forced by nearly sharp constraints](lengths.md).
   A constraint on changes to an earlier prefix also restricts
   later continuations. A union estimate counts overlaps only once.
3. [Passing to stationary limits and cutting loops](returns.md).
   On a component of positive entropy an entrance is available.
   If an exit is available too, the ratio of entropy to scale
   is at most $\delta_2$. Higher ratios require intervals on
   which the conditional entropy vanishes.
4. [Checks and remaining questions](checks.md).

The proof does not assume transitivity of $X_q$ or the existence
of a common margin on the samples. In particular the exit length
used in the proof can depend on the chosen sample.
