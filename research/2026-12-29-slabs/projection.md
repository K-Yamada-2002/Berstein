# Pulling back the width ratio for a replacement of both pasts

[Restart offers](../2026-12-29-restart/cover.hpp) can be entirely
outside the parent interval on one or both axes. Use increasing
coordinates on both, after reflections. In one parameter box let
$\rho\in J=[A,B]$ be the positive parent ratio. Let the child
intervals have endpoints $p_i,q_i$ and widths $w_i=q_i-p_i>0$ in
their respective parent units. A common positive factor in both
coordinates, a translation on each axis or translation by the
parameter-dependent reference used in
[the centered test](../2026-12-29-window/center.hpp) is allowed,
provided the target uses exactly the same convention.

$$
 H(z)=\frac{p_1+z w_1+\rho(p_2+z w_2)}{1+\rho},
 \qquad \lambda=\rho w_2/w_1 .
$$

The child table has closed bins in $\lambda$. In a bin $I=[C,D]$
the available child values after any interchange and reflection
form a finite union $S_I$ of closed intervals. A ratio cut itself
may use either incident bin. Use the surviving bins from the
old test, with outward width bounds $0<l_i\le w_i\le h_i$ and
$A l_2/h_1\le\lambda\le B h_2/l_1$. For any possible bin use
$$
 J_I=\left[\operatorname{clip}_J(C l_1/h_2),
           \operatorname{clip}_J(D h_1/l_2)\right].
$$
Indeed $\lambda\in I$ forces $\rho\in J_I$. Empty preimages
may be replaced by an endpoint, adding a conservative test.
These bounds were motivated by the fixed-ratio calculation of
[Tang and Lu, sections 4.3–5.3](https://hexagonmath.org/pdf/2612.07181v1#page=5).
We only need elementary interval projection here, without a
monotonicity assumption for distortion when a replacement lies
outside its old parent.

For $[u,v]\subset S_I$ use the interval
$$
          [\,\sup_{J_I} H^+(u),\ \inf_{J_I} H^-(v)\,] ,
$$
where $H^\pm$ uses the outer upper or lower bounds on **both**
endpoints on each axis in the interpolation $(1-z)p_i+zq_i$.
The extrema in the ratio occur at the ends of $J_I$.
A reversed interval contributes nothing. Take a union within
each bin, then an intersection of these unions over all bins.
This proves a uniform offer. For the true parameters choose the
bin of the actual ratio, then use the band covering the required
height there. The same child words are used throughout. The band
in their row can depend on the ratio.

In exact arithmetic this contains the result of first intersecting
the child bands in normalized coordinates and then projecting
using $J$. Indeed if $[u,v]$ is a component of the common child
set, every normalized **component** containing it has a smaller
or equal left endpoint and larger or equal right endpoint. Use
monotone interpolation bounds on each axis (take endpoint hulls
in order), then restrict the parent ratio. If bands are stored
separately even when adjacent, compare with the old test also
using separate bands.

For a strict example take $p_1=-1,p_2=7/4$, both widths $1/4$,
$J=[19/20,20/19]$, with the cut at 1. Take $S_-=[2/5,1]$
below the cut and $S_+=[0,3/5]$ above it. Here $\lambda=\rho$.
The base point $H(0)$ increases from $3/8-11/312$ through $3/8$
to $3/8+11/312$. Intersecting before projection gives no uniform
offer, since $22/312>1/20$. Separate projection gives
$[19/40,21/40]$. This example only compares local operations.

[The implementation](slabs.hpp) uses base bins only. The positive
cuts are exact reciprocals of the negative cuts in units of
$Q=2^{40}$. For a cut encoded by $c$ on the negative side and
width bounds $u,v$ (after a common scaling), compute $cu/v$ or
$Q^2u/(cv)$, with floor for a lower bound, ceiling for an upper.
The result is clipped before conversion to 64 bits. Since
$0<u,v,c\le Q$, the numerator including any addition for the
ceiling is below $2^{121}$. The other integer bounds are those
in [the previous proof](../2026-12-29-restart/argument.md#整数計算).
The recursion intersects the projected intervals as it enumerates
them. It removes only positive-length intervals.
