# Prescribing coefficient accumulation sets by nested finite tests

Let $K$ be a nonempty compact subset of $[0,\infty)$ and $E$
a compact subset of $K$, possibly empty. Consider the irrationals
of finite Lagrange constant with
$$
                       E\subset h_0(\Omega(\alpha))\subset K.   \tag{9}
$$
Use an integer alphabet from $1$ to $m>\max K$. Every sequence
of interest is eventually in this alphabet. Use the dimension
and window conventions of [the variational formula](limits.md).

At level $n$ use all words $v$ of length $2n+1$ on this alphabet.
Let $I_v$ be the closed hull of the possible central heights with
these digits. Take the two independent outward CF prefix images
of the full one-arm hull, with the central digit added. Retain
$v$ if $I_v\cap K\ne\varnothing$ and use all consistent unit
overlaps. Make the list of cyclic strongly connected components
$C$ satisfying
$$
                          E\subset \bigcup_{v\in C} I_v.          \tag{10}
$$
Define $g_n=\max_C d_C$ on this list, taking zero on an empty list.

* (9) is possible exactly when every list is nonempty.
* Both Hausdorff and packing dimension of the set in (9) equal
  $\lim g_n$, with $g_n$ nonincreasing. When (9) is possible the
  dimension is attained on a single choice of the whole bilateral
  window limit set.

Indeed any admissible $W$ for (9) projects into one component
by strong connectivity and witnesses every required height there.
Conversely each qualifying component projects inside a qualifying
component at the previous level, because all the hulls shrink
under extension of a word on both sides. Choose a nested chain
as in (8) attaining the limiting dimension. On the intersection
$W$ every $h_0$ belongs to $K$, since the diameters of $I_v$
tend uniformly to zero. For any fixed $e\in E$, choose at each
level a path in that component with $e\in I_v$ at its center.
Every subsequential limit as the level tends to infinity lies
in $W$ and has $h_0=e$. Thus $W$ satisfies (9). It is admissible
and its dimension is the limit along the chain. Apply (5).

The argument only needs nested enclosing intervals of uniformly
vanishing width in place of the exact hulls. For rational or
algebraic finite unions of closed intervals both set comparisons
are finite exact tests. Finite-stage arm dimensions can be
approximated using [word sums and loops](notation.md#dimension-facts-used-below).
No convergence rate as $n$ increases is asserted.

## Examples of the test

* Take $K=E$ to specify all accumulation values. To specify
  exactly $F$ on $[c,\infty)$ for a compact $F$ with $c\in F$,
  use $E=F$, $K=[0,c]\cup F$. If $c>0$ is missing from $F$,
  replace $[0,c]$ by $[0,c-1/j]$ and take the union over all
  sufficiently large integers $j$, since the accumulation
  set is closed. In particular for the
  [earlier problem with a free initial interval](../2026-12-28-marked/limits.md)
  take $E=[3.64,c]\cup F$, $K=[0,c]\cup F$. The limiting formula
  also applies when $F$ has large dimension. It need not evaluate
  the limit in closed form.
* Take $K=[0,t]$, $E=\{t\}$ to obtain (8) with **no slack** at
  the upper end, replacing $p_C>a_n$ by (10). In particular, if
  $I_v=[l_v,r_v]$ and
  $$
          b_v=\min_{\gamma\ni v}\ \max_{u\in\gamma}l_u
  $$
  over closed walks through $v$ in the full graph, the $n$th
  outer set for $L$ is exactly
  $\bigcup_{v:b_v\le r_v}[b_v,r_v]$. It decreases to $L$ in any
  bounded height range for which the alphabet is large enough.
  A marked vertex must be on a closed walk with all lower bounds
  at most $t$, and that is sufficient at this level. For the
  analogous outer set for $M$ use the minimum of the largest
  lower bound on a bilateral path through $v$. Reachability
  from and to cycles suffices. Compactness of the nested centered
  path sets gives exactly $M$ in the limit. Neither finite outer
  set proves membership at a point by itself.
