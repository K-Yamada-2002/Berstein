# Arithmetic of the log scales

Keep the assumptions (1) and the notation in [the profile formula](profiles.md).
Every $\exp(\lambda_b/2)$ is an algebraic integer greater than
one of norm one in the quadratic field of $b$. Indeed the cycle
matrix can be chosen positive with determinant one. Its fixed
point is the periodic tail before the head, and the integral
unimodular head leaves the field unchanged.

Within a single field the finitely many periods are commensurable.
For completeness the subgroup of logs of positive norm-one units
is locally finite, since a bounded log interval bounds both
real embeddings, hence bounds the integral trace, leaving only
finitely many possibilities. A nonzero discrete subgroup of
the real line is cyclic. Periods coming from different quadratic
fields are incommensurable, since a common positive power would
be a rational unit greater than one. In fact the generators
from any finite list of different real quadratic fields are
linearly independent over the rationals. For an integer relation
of logs take the corresponding product equality and apply all
automorphisms of the compositum. Each log changes by the sign
of the associated quadratic character since the conjugate unit
is the reciprocal. Multiply by the chosen character and average
to isolate any one coefficient.

## The field alternatives

The [trace argument](../2026-12-28-conjugates/README.md#2-trace-degree-and-periodicity)
gives three cases.

* If $t$ has degree two, the two arms at **every** maximizing
  vertex are in the field of $t$. Thus $F$ in (11) is periodic
  with a common log period. The formula permits a constant.
* If $t$ is rational, the two arms at each vertex lie in one
  quadratic field, which may depend on the vertex. No two tied
  maxima are possible in $P$, by the
  [parity argument](../2026-12-28-conjugates/ties.md) and
  the even separation in $P$. The summands for each field
  form a periodic function. Cancellation between nonconstant
  functions of the different fields cannot give a constant
  on the full orbit, by the independence just proved.
* If $t$ has degree four, there are exactly two quadratic
  fields in use. For each $v\in E$ one arm is in each of
  them. Indeed the irrational parts of a sum of two quadratic
  irrationals in different fields identify the two fields.
  In a compositum the two terms have distinct nontrivial
  characters, so projection to characters recovers them.
  There is no tie in $\mathbf a^v$, since two equal heights
  with quadratic exterior arms force degree at most two by
  the [two-site identity](../2026-12-28-conjugates/ties.md).
  Here $F$ is nonconstant, and it has **no nonzero period**.

## Nonconstant in each of the two independent phases

We prove the last assertion. Interchange the two arms in (10)
where needed, writing $D_v,H_v$ for the corresponding two
half-line measures, the first for field one. There is no
angular condition in (10). Let $P_1,P_2$ be respective common
log periods for their fields. Apart from the positive fixed
factor, the function whose diagonal gives $F$ is
$$
  G(z_1,z_2)=\sum_{v\in E}
          \iint_{u+w<1}dD_v^{[z_1]}(u)dH_v^{[z_2]}(w).
$$
It is continuous on the product of the two circles, with the
diagonal orbit dense. Average over the second circle only.
The average of $H_v^{[z_2]}$ has mass $c_v h^s$ on $[0,h]$
for every $h>0$, with $c_v>0$, by continuous dilation invariance
after averaging. Thus the resulting function is
$$
              G_1(z)=\int_{[0,1]}(1-u)^s\,dD^{[z]}(u),
              \qquad D=\sum_v c_v D_v .
$$
The measure $D$ is nonzero and singular, since a finite sum
of the arm measures is supported on a null set. If $G_1$ were
constant, setting $a=e^{-z}$ would give
$$
           \int_{[0,a]}(a-u)^s\,dD(u)=c a^{2s}
                        \quad\text{for every }a>0 .
$$
Taking a Laplace transform on $(0,\infty)$ gives
$\int e^{-p u}\,dD(u)=c\Gamma(2s+1)p^{-s}/\Gamma(s+1)$
for all $p>0$. This would make $D$ a constant multiple of
$u^{s-1}du$. Uniqueness here follows even by multiplying by
$e^{-u}$, pushing to $[0,1]$ under $e^{-u}$ and using polynomial
approximation. This contradiction proves $G_1$ nonconstant.
The other one-variable average is nonconstant for the same
reason.

In particular $F$ on the line is nonconstant. If $h$ were a
period, continuity and density would give invariance of $G$
under $(h,h)$, hence invariance of both averaged functions
under $h$. A nonconstant continuous periodic function has
a discrete period group, so $h\ne0$ would force $P_1/P_2$
rational. This proves the assertion.

## A test involving a single dilation

In the degree-four case, for every fixed $c>0$, $c\ne1$,
$$
  \liminf_{r\downarrow0}
    \frac{d(t)-d(t-cr)}{d(t)-d(t-r)}
     \ <\ c^{2s}\ <\
  \limsup_{r\downarrow0}
    \frac{d(t)-d(t-cr)}{d(t)-d(t-r)} .                      \tag{12}
$$
Indeed $G(z_1-\log c,z_2-\log c)-G(z_1,z_2)$ has zero
integral and is not identically zero. It takes both signs
on the two-torus. Apply (11), positivity and recurrence.
This excludes regular variation of the decrement and any
single periodic leading coefficient in log scale. At a
quadratic $t$ a dilation by the exponential of a common
log period always gives limit $c^{2s}$ with a power error.
Neither alternative rules out such an endpoint on its own.
