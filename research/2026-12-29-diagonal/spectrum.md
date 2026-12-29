# Difference sets at two scales

Let $K$ be a set from the [near-diagonal law](law.md), possibly
with one of the finite disjoint entrances there. Write
$$
                       A=K-K,\qquad D=\min(1,2d).
$$
The estimates below also apply to any fixed open neighborhood
of 0 intersected with $A$. For $0<\theta<1$, use the Assouad
spectrum with $r=R^{1/\theta}$, the infimum of $s$ such that
$N_r(A\cap B(t,R))\le C(R/r)^s$ at all $t\in A$, $0<R<1$.
The ordinary dimensions are
$$
                \dim_H A=\dim_P A=\overline{\dim}_B A=D .
$$
In contrast the estimates for the spectrum are
$$
 \boxed{
 \min\left(1,D+\frac{\kappa(1-D)\theta}{1-\theta}\right)
   \le\dim_A^\theta A\le
 \min\left(1,2d+\frac{d\theta}{1-\theta}\right).}             \tag{8}
$$
In particular for $\theta\ge 1/(1+\kappa)$ the spectrum is
identically 1, and both quasi-Assouad and Assouad dimensions
are 1. The lower bounds come from the single center 0 at
**every** sufficiently small $R$. For $d<1/2$ take $\kappa$
smaller than $d/(1-2d)$, as well as satisfying the power bound
in (4).

## Cylinder images at arbitrary relative resolution

For any two terminal sets $K_i,K_j$ the image
$f(K_i\times K_j)$ under a smooth scalar function with both
partial derivatives nowhere zero on the working square has
Hausdorff dimension $D$. The upper bound is by regularity.
For the lower bound extract regular Cantor sets of dimensions
arbitrarily close to $d$ by taking all length-$n$ loops at the
respective vertices. For $s<d$ the sums of minimum derivative
powers of exponent $s$ tend to infinity by the path estimates.
The disjoint branch measures with weights proportional to these
powers give the required lower dimension. Use the disjoint
intervals of the loop images and the common hull of their limit
set to present the smooth full shift. Non-essential affinity in
the sense required here follows by the
[logarithmic derivative argument](../2026-12-28-double-430/dimension.md#3-the-lower-bound-in-a-prescribed-interval).
In that argument one can use two distinct equal-digit-length
words of the new full shift by concatenating two different loop
labels in both orders. Apply
[Moreira's image dimension theorem, Theorem 1](https://arxiv.org/pdf/1611.00933#page=1)
and let $s$ increase to $d$. The argument also gives the stated
ordinary dimensions for $A$ with any fixed entrances, including
after restricting to a common small cylinder near the diagonal.

Here is a quantitative consequence which uses no uniform rate
from the external theorem. On either side use prefix intervals
including the entrance, and stop when their lengths first go
below a threshold $L$. All their lengths are in $[cL,L]$ for
small $L$, with $c>0$ independent of the prefixes, by distortion
and finite branching. For any such pair let $P$ be the image
under subtraction of the two compact pieces. Then for every
$0<s<D$,
$$
                     N_r(P)\gg_s (L/r)^s,\qquad 0<r<L.     \tag{9}
$$
To see this normalize subtraction by dividing by $L$ and
subtracting a constant. The two normalized univariate maps
range over a precompact family in $C^1$, with derivatives of
absolute value between two fixed positive constants. Indeed
subtract the value at a fixed point of $J$ and use (1) of
[the operator proof](operator.md) with $0\le r_U\le1$.
A smooth fixed entrance composed after a shrinking prefix
converges after rescaling along subsequences to a nonsingular
affine map composed with a limit branch shape by Taylor's formula. For bounded prefix
length there are just fixed smooth maps with varying scale.
Thus the limits are smooth with nonvanishing partials.

For each map in that compact closure choose a scale $0<u<1/16$
where the image contains at least $u^{-s}$ points separated
by more than $10u$. This is possible by the dimension $D>s$.
The same points work with separation $8u$ on an open neighborhood.
Use a finite subcover separately for each terminal pair. In
particular all chosen scales are at least some $u_*>0$.

Starting with a pair stopped at $L$, take one preimage of each
selected point. Continue the two branches there to the first
crossing of $uL$ in absolute interval length, retaining the
parent if already below it. Each new image has diameter at
most $2uL$, and different new images are separated by at
least $4uL$. Repeat down the tree with the new thresholds,
splitting probability equally among children. At threshold
$L'$ each descendant has mass at most $(L'/L)^s$.
Stop upon first reaching $L'\le r$. A ball of radius $r$
meets only boundedly many final images since different ones
are separated by at least $4u_*r$ at their split. This proves
(9). This use of a finite subcover avoids assuming uniform
lower bounds at all small scales from a Hausdorff dimension
formula alone.

## Upper and lower counts

In $|X-Y-t|\le R$, first stop $X$ at scale $R$. There are
$O(R^{-d})$ such intervals by regularity and separation.
For each one there are boundedly many possible stopped
intervals for $Y$. Each pair takes $O((R/r)^{2d})$ balls at
scale $r$ to cover its differences, by regularity again. Thus
$$
 N_r(A\cap B(t,R))\ll\min(R/r,\ R^{-d}(R/r)^{2d}),\qquad
                    0<r<R\ll1 .                          \tag{10}
$$

Let $\rho=R^{1+\kappa}$. The tube estimate (4) for translations
shows that $A$ comes within $\rho$ of every point of $[-R,R]$
for small $R$. Thus for $r\ge\rho$ the count at center 0 is
$\gg R/r$. For $r<\rho$ choose $\gg R/\rho$ differences in
$[-R/2,R/2]$ separated by at least $10\rho$, using the same
estimate. Stop the two coordinates at scale $\rho$ at each
chosen difference. The resulting images lie in $[-R,R]$, are
mutually separated by at least $6\rho$, and each contributes
$\gg_s(\rho/r)^s$ by (9). It follows that
$$
 N_r(A\cap B(0,R))\gg_s
            \min(R/r,\ (R/\rho)(\rho/r)^s).               \tag{11}
$$
Substitution of $r=R^{1/\theta}$ in (10) and (11), followed by
$s\uparrow D$, proves (8). The same lower count at any fixed
$\theta$ sufficiently close to 1 forces the quasi-Assouad result
directly, since the definition allows $r\le R^{1+\delta}$ for
each sufficiently small fixed $\delta>0$ before taking
$\delta\downarrow0$.

## If the ordinary dimension is subcritical

For $d<1/2$ and any interval $I\subset[-R,R]$ of length
$\ge c_0R$ the largest gap in $I$ satisfies
$$
 R^{(1-d)/(1-2d)}\ll_{c_0}
        \sup\{|U|:U\subset I\setminus A\text{ an interval}\}
                       \ll R^{1+\kappa}.                 \tag{12}
$$
The upper bound is the translation result. For the lower
bound set $r=\epsilon R^{(1-d)/(1-2d)}$. By (10) at radius
$2R$ the $r$-neighborhood of $A$ inside $I$ has length at most
$C\epsilon^{1-2d}R$. Taking the constant $\epsilon$ sufficiently
small leaves a point in the middle half of $I$ outside this
neighborhood. Thus a power improvement over density at scale
$R$ can hold in both directions and at every scale even for a
compact set of zero length with gaps in every interval.
