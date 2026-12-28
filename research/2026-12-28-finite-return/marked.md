# Effective local estimates at every rational level

Use the [marked definitions](../2026-12-28-rational-dimension/README.md):
$D_q(\rho)$ consists of the two outward arms $(x,y)$ at a
central digit $a_0$ with
$$
          |a_0+x+y-q|\le\rho,\qquad \sup_i h_i\le q+\rho .
$$
Here $q$ is rational, all digits are bounded by $A\ge2$ and
$0\le\rho\le1$. The unrestricted case follows by first taking
$A\ge q+1$. Write $D_q=D_q(0)$ and $D_q^*$ for the subset with
$\sup_{i\ne0}h_i<q$. Use base two logarithms, with dimension
zero for the empty set.

Set $\delta_*=\dim_H D_q^*$. For each rational $\epsilon>0$
one can compute from $q,A,\epsilon$ alone a constant $C$ such
that, for all intervals $I$ of length $2R$,
$$
 N_r(D_q(\rho)\cap(I\times\mathbb R))
     \le C(R/r)^{\delta_*+\epsilon},\qquad
             0\le\rho\le r\le R\le1 .                         \tag{10}
$$
The constant is independent of $\delta_*$. The roles of the two
coordinates can be exchanged. Moreover the exponent $\delta_*$
here can be replaced by the supremum of first-arm scores of strict
finite loop families with a finite entrance, including zero in
the supremum.

## Graph and effective errors

For each $a_0=1,\ldots,A$ construct the
[balanced graph](../2026-12-25-general-rational-fiber/README.md)
with the full languages on the two arms and $x+y=q-a_0$.
Its policy depends only on its finite vertex. By the proximity
bound proved there, on every branch with a nonempty exact
equation fiber, **without** the noncentral guards, pairs of
interest can be moved by at most $C_0 r$ to an infinite path
of that graph. Take $C_0\ge1$ a common integer upper bound on
the computed constants. If the equation fiber is empty, we
instead have a computable lower bound $\gamma>0$ on the sum
error. Such a branch contributes only for $r\ge\gamma$, when
we can simply add $(3+1/\gamma)^2$ to the covering constant.

Take $P$ the total number of graph vertices, increased to at
least one, and choose
$$
 h=16+2\lceil\log(P+A+1)\rceil.
$$
For the [geometric estimates](geometry.md), the ratio of the
two cumulative continuants is within $2(A+1)$ of one.
Thus every fragment has continuant ratio within $2(2(A+1))^2$
by the concatenation inequalities. Since differences of the
two full arms have equal absolute values, the two remaining
values at a common prefix have differences comparable by a
factor at most $4(2(A+1))^2$. These bounds are below $2^h$.
Each residual equation has nonzero determinant.

Take any integer $m\ge64h$ with $4(h+12)/m\le\epsilon$.
For $u,L$ as in the [return estimate](coding.md) put
$$
      C_1=1+(2+2^{5h})C_0,\qquad
      G=u+\lceil\log C_1\rceil+20h .
$$
For a projected path and any cut $i$ through the second stop $b$
in the [local estimate](local.md),
$$
       S_i\le S_b\le\log(1/r)-G+h .
$$
The original arms agree with the projected ones through the
prefixes at $i$. A first difference at or before that cut would
require a difference of at least $2^{-10h-S_i}$ in a coordinate
by the gap estimate, exceeding $C_0r$. At the digit read at $i$,
the outward fractional remainder therefore changes by at most
$2^{2+3h+S_i} C_0r$ by inversion of that arm prefix. The inward
one changes by at most $C_0r$ from the opposite full arm.
Thus the projected path obeys
$$
   D_i=q-H_i+e_i\ge0,\qquad
   e_i=C_1 r 2^{S_i}\le2^{-u-2+S_i-S_b}.
$$
The error prescription depends only on the prefix, even when
the stop is different for different paths.

The return estimate gives lists with a common entrance, exact
sum and a strict uniform margin for every other site. The
[score calculation](geometry.md#loop-scores) bounds their scores
by $\delta_*$. Apply (9) with $F=A$ and $D$ equal to the
supremum of the scores with such entrances. This proves (10)
with effective $C$ after adding the empty-branch constants.

## Consequences and limitation

The upper Assouad dimension of $D_q$ is at most the score
supremum. Conversely the score bound gives
$$
 \sup(\{0\}\cup\{\text{strict family scores}\})
 \le\dim_H D_q^*\le\dim_H D_q\le\dim_A D_q .
$$
Hence all these values agree. The same argument works for each
projection since at each central digit the exact relation is a
reflection. This is a finite proof of the earlier dimension
theorem. The same graphs permit enumeration of all the strict
lower bounds. For a proposed family, enumerate $H$ initial loops
at the entrance, and every loop with $H$ following loops and up
to $H$ preceding loops, including all earlier digits if the
entrance is reached. For each site in the entrance or tested
loop use the upper height with free distant tails. Inward
fractions reaching the center are continued far enough along
the opposite arm as well. With at least one digit per arm in
each loop, all errors tend uniformly to zero. Thus strictness
is detected in finite time when present.

One use of the **computed** constant in (10) is to turn an
isolated finite sample into a dimension lower bound. Suppose
$R>r$ and we have $b$ actual pairs in $D_q(r)$ with first
coordinate in an interval of length $2R$ and mutual distance
greater than $2r$. Then
$$
           \dim_H D_q\ge\frac{\log(b/C)}{\log(R/r)}-\epsilon.
$$
Finite paths without verification of the height bounds do not
suffice for this application. The constant also makes the
upper estimates for [forbidden words](../2026-12-28-rational-dimension/graphs.md)
effective: stop at the first $Q^{-2}\le r/8$ on each arm,
where distinct stops have gaps at least
$r/(32(A+2)^3)$ at the first disagreement. Thus a square
of radius $2r$ accounts for at most
$A(2+128(A+2)^3)^2$ stopped words. Use (10) with $R=1$
and sum over dyadic scales with $\epsilon/2$ in the exponent.
The ratio for geometric summation is bounded by $2^{-\epsilon/2}$
independently of the dimension. The initial scale costs a
computable constant by direct enumeration.

In this marked application the entrance
length here is unbounded. In particular, this argument does
not compute $\delta_*$ from above. It does not decide whether
a given rational $q$ has a marked representation.
