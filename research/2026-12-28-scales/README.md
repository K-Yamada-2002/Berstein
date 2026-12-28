# Increments at every scale near 4.1 outside a small set of base points

2026-12-28 UTC. Research proposal on top of Berstein `9eab430da914a1834c43b3521fc15499bee58829`.
The new step is to keep the residual arguments fixed during the
renewal count, then vary the height cap during a sum of differences
of smoothed distributions. This gives simultaneous estimates down to
arbitrarily small widths. It also controls the cost of the exceptional
set in Hausdorff content, including deviations of the dimension
increment on points of the spectrum itself.

## Statement

Let $q=41/10$. Let $d(t)$ be the Hausdorff dimension of projected
one-sided continued fraction tails in the two-sided shift $X_t$ of
sequences with every Perron height at most $t$. Define
$$
 s=d(q),\qquad \delta=\dim_H D_q,\qquad P=2s-\delta,
$$
where $D_q$ is the set of left fractional arms at a designated
height $q$ in $X_q$. The [exact fiber](../../theory/verified/sharp-pressure-410.md)
has $0.24449384479379<\delta<0.24449384479380$ and the
[pressure bounds](../../theory/verified/grid-pressure.md)
give $s\ge5/8$, hence $P>1.005$. In particular $d'(q)=0$.

For $0<r\ll1$, $\sigma=\pm1$, $0\le y\le1$, put
$x=q+\sigma r(1+y)$. Let $V_r(y),W_r(y)$ be the infimum and supremum
over **both** signs of $h$ and **all** $0<|h|\le r$ of
$$
              r^{1-P}\frac{|d(x+h)-d(x)|}{|h|}.
$$
We suppress $\sigma$ in this notation. There exist
$0<c<C$, $0<\tau<1$, $\eta>0$, $p>1$, independent of $r,\sigma$, with
$$
 \begin{aligned}
 \mathcal H^\tau_\infty
     \{y:V_r(y)<c\ \text{or}\ W_r(y)>C\}
       &\ll r^\eta,\\
 \|(W_r-C)_+\|_{L^p[0,1]}&\ll r^\eta.                 \tag{1}
 \end{aligned}
$$
Content uses arbitrary countable interval covers and the sum of
diameters raised to $\tau$. There is no lower cutoff on the widths
and the same exceptional set works for all widths.

* The [short-window theorem](../../theory/verified/short-window-410.md)
  already gives both comparisons for all base points with
  $|h|\ge(3r)^{1+\kappa}$. It is the range below this threshold that
  requires work here.
* Away from the exceptional set $x$ is in the support of variation
  of $d$, hence in $L_3\cap M_3$ by the
  [support theorem](../2026-12-28-components/support.md)
  and the low-height alphabet restriction. In fact arbitrarily
  close **on either side** one can use periodic ternary witnesses
  with one maximal position per least period.
* The estimates imply strong bounds on normalized derivatives and
  hold eventually on any prescribed geometrically decreasing sequence
  of scales outside a set of directions of dimension at most $\tau$.
  See [consequences](scales.md#consequences) for the precise quantifiers.

The constants need not be effective. This is a proposed theorem,
conditional on the analytical arguments in the linked work in this
draft, especially the [moving-cap estimate](../2026-12-28-absolutely/diagonal.md).
No new interval is asserted. The estimate permits short gaps, and it
does not identify an exact leading constant for the derivative.

## Proof and checks

1. [Prefix families and renewal with two fixed arguments](prefixes.md)
2. [Comparison to dimension increments using long independent tails](pressure.md)
3. [Simultaneous bounds and consequences](scales.md)
4. [Reproduction, inputs and limitations](replay.md)

## Arm-pair counts

Write $N_w$ for the number of radius-$w$ balls required to
cover pairs of fractional arms. With the same type of exceptional
cover, in every window containing $x$ of width $0<w\le r$,
$$
        N_w\asymp r^{-\delta}(w/r)^{1-2d(x)}.
$$
This holds both for all designated sites in the closed window
with global height at most its upper endpoint, and for just
the unique maxima per period of periodic witnesses strictly
inside the window. See [the proof](covers.md) and the
[smoothing bound with a continuant cutoff](bands.md).
For general $x$ in the Markov spectrum in the conjectured
range we get [the critical exponent without a tolerance](typical.md)
outside an exceptional set of Hausdorff dimension strictly below
1. The multiplicative constants there may depend on $x$.
