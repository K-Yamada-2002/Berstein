# A nonzero limiting measure for simultaneous endpoints

Use $\nu_N$ from [the jump calculation](endpoints.md), for
instance with $T=1$. For each pair counted there retain
the mass $r^\delta$ but mark the **relative denominator**
$m/N$. Call this measure $\rho_N$. In this note the power
exponent $c>0$ may be reduced finitely many times. We show
$$
 \sup_b |\rho_N([0,b])-\rho([0,b])|=O(r^c)                      \tag{18}
$$
for a nonzero measure $\rho$ of bounded density supported
on an interval $[a,1]$ with $0<a<1$. Its density is bounded
below by a positive constant almost everywhere on each
$[a',1]$ with $a'>a$. In particular it has a unique median.

## 1. Testing visibility in the charts

By [the endpoint bound](endpoints.md) it suffices to count
$m\in[\kappa N,N]$ for a fixed small $\kappa>0$.
Conversely all pairs in this range with both endpoints visible
are in the fixed window for large $N$ by (15).
A candidate consists of a reduced center $l/m=c$, such that
$q-3-c$ has **the same reduced denominator**, and a choice
of sign $\eta=\pm1$. For $\eta=+1$ take
$$
                 x=c+\alpha_m,\qquad y=q-3-c-\beta_m .
$$
For $\eta=-1$ take $x=c-\beta_m,\ y=q-3-c+\alpha_m$.
In either case the desired condition is
$x,y\in K_{q,N}$. This suffices by uniqueness of incident
endpoints. For any contributing pair $x+y=q-3+O(r^2)$.
Here we work with lifts in the chart of (6), where the
centers are interior for large $N$.

Use [the rectangles (2)](law.md#1-partition-by-exact-pairs).
All contributing pairs are counted once since the proof of that
partition uses only proximity to the exact pair. In fact every
one lies at distance at least $\gamma r$ from each relevant
rectangle boundary for a common $\gamma>0$. In a candidate sum
one can therefore insert a Lipschitz weight in each coordinate,
one on the part at least $\gamma r$ inside the interval and
zero up through distance $\gamma r/2$ inside. Use a piecewise
linear function of both signed distances divided by $r$.
There is no effect on the actual count. In scaled coordinates
all these weights have bounded Lipschitz constant.

Generate the candidate from a primitive column $(u,v)$
as in (5) of the length calculation, using $U$ and
$m/N=(v+p_U u)/\sqrt h$. Only a fixed finite list is needed.
The test for the reflected denominator is constant at a fixed
vertex and column. In fact, up to sign,
$$
      [V]^{-1}\begin{pmatrix}-10&10(q-3)\\0&10\end{pmatrix}[U]
$$
is the primitive integral residual of the terminal vertex.
It is primitive since the two word matrices are unimodular.
The greatest common divisor of the two entries after application
to $(u,v)^{\mathsf T}$ must be 10, necessarily and sufficiently.
The reflected reduced column in the $V$ chart is this output
divided by 10, with the sign making the overall denominator
positive. Equivalently use
$y=y_*-(c-x_*)$ plus its indicated signed radius.
Thus both scaled coordinates are computed by (3)–(7)
of [the length calculation](law.md), with error $O(r)$ after
symmetrizing the radii. Include the sign of $[U]$ in this test.

Other rational holes need only be considered for
$n\in[\kappa_0 N,N]$ with a small fixed $\kappa_0>0$, using
the guard on the full chart rectangles. For comparisons in
either coordinate, write the center in the **first** coordinate
as $l'/n$ or $q-3-l'/n$. In the second case keep the numerator
over $10n$ without reduction. Thus it is
$$
         [U] (u',v')^{\mathsf T}
$$
as an integer column of denominator $n$ or $10n$.
The list of columns needed is finite as in (16). For the
reflected test the requirement that this column arise from a
reduced input $l'/n$ is again a finite test. To see that it
does not require the past modulo 10, write $C$ for the displayed
reflection matrix. The column must be of the form
$C[V] (a,b)^{\mathsf T}$ for a primitive $(a,b)$ with positive
original denominator. Thus $[U]^{-1} C[V]$ is the other residual,
up to sign the adjugate of the first since $C^2=100\,\mathrm{Id}$.
One can use both signs in the column search and orient by the
denominator in the first coordinate. In both cases the tests
on the column are independent of the middle path. Requiring
the first-coordinate denominator positive also gives positive
original denominator, since $C$ multiplies denominators by 10.
Use a list large enough on the full support of the two weights.

The actual boundary's own hole is omitted from each list when
testing visibility at that endpoint. A different center cannot
coincide with it since both original fractions are reduced in
the corresponding coordinate. In a comparison with a different
center the integer $k$ of (16) is fixed by the columns and
orientation, by the determinant formula. The ratio $n/m$ is
the quotient of two linear functions of $p_U$ there, with
the factor 10 removed for the unreflected test. The signs
are determined by the endpoint choices. Hence the symmetrized
comparison has a fixed truth value locally in $p_U$ except
at finitely many points. Indeed its equality reduces to the
polynomial of (16). Its roots are simple on the compact
active range by the same argument, including the factor 10
in the determinant when comparing two unreflected fractions.
The scaled endpoints before symmetrizing have error $O(r)$,
so the truth value is unchanged outside an $O(r)$ neighborhood
of this finite set. This proves the asserted reduction even for
endpoints arbitrarily close to a second hole.

## 2. Convergence with a rate

The resulting count uses the same data as (8) of the
[length proof](law.md), with a bounded piecewise Lipschitz
function in place of $G_j$. There are two additional types
of cuts.

1. The tests for the candidate denominator, the other denominators
   and the distribution threshold $m/N\le b$ use
   $h=H_i(p_U)$, of exactly the type already treated.
   Take $\kappa\le b\le1$ so the smooth bounds are uniform in $b$.
2. The finitely many exceptional $p_U$ in Section 1 cost
   $O((w+r)^\delta)$ in the $r^\delta$ normalization if
   thickened by $w\ge r$, by (17). The same estimate holds
   counting paths in an enlarged band. For a fixed $U$,
   $F_V([0,1])$ meets an interval of length $O(r)$ determined
   by $U$, since the path has an exact continuation. The scales
   $\ell_V$ are comparable to $r$, giving boundedly many choices
   by bounded nesting. The two full words determine the underlying
   path, and there are only boundedly many final lookaheads.

Use the same suffix length and Lipschitz smoothing in $h$
as in [Section 3](law.md#3-uniform-renewal-with-sharp-cutoffs).
For the second type of cut take the value at the replaced
ratio $p_Z$ in the renewal sum, using any fixed convention on
the boundary. The replacement error is charged to the exceptional
set of actual $p_U$ in item 2 since $|p_Z-p_U|=O(r^\gamma)$.
No regularity in $p_Z$ is needed to apply (9) with suffix fixed.
The $O(r)$ error in each scaled coordinate in the Lipschitz
weights also costs $O(r)$ in total. Thus the comparable-scale
difference of distribution functions is $O(r^c)$, uniformly
in $b$. The same estimates give mass $O(b_2-b_1)+O(r^c)$
on any interval $[b_1,b_2]\subset[\kappa,1]$. Indeed for
fixed suffix, requiring $m/N$ in the interval restricts $h$
to length $O(b_2-b_1)$ in the residue integral. This proves
(18) with a bounded density and support in $[\kappa,1]$.

## 3. A common exposed boundary occurs with positive frequency

The following [short calculation](crossing.py) uses the
[paired graphs with accepted entrances](../2026-12-28-double-430/mixed.md#recovering-the-arms-and-bounding-every-competitor).
For this calculation call stream 1 the first arm and stream 0
the second. The names can be interchanged by symmetry. At both
values of $q$ there is a cut with emitted suffixes and next
digits as follows.

|arm|last nine digits|next two digits|
|---|---|---|
|first|211222121|33|
|second|221122111|32|

At the cut the residual from first to second is
$\left(\begin{smallmatrix}10&0\\1&10\end{smallmatrix}\right)$,
up to sign. The [integer trace](crossing.json) records the two
paths from vertices 970 and 5103 to 124 and 556 respectively,
and the two continuations. The checker also tests the propagation
of the residual identity from all accepted entrances on every
edge, and strong connectivity on the marked component.
Consequently evaluating both emitted words at 0 gives reduced
fractions $c,c'$ of a common denominator $m$, with $c+c'=q-3$.

Let $x_*,y_*$ be the exact continuation of any such occurrence.
For both displayed histories and futures, the scaled distance
from the rational center is between $1/q$ and $1/q+0.019$.
This follows from the continuant formula
$$
      m^2|x_*-c|=\frac{1}{3+\theta+1/(d+z)}
$$
with $\theta$ given by the reversed nine digits applied to
$[0,1]$, $d$ the second future digit, and $1/4\le z\le4/5$.
The four corner checks for each history are in the trace.
The signs of the two displacements are opposite. Suppose
$0.8N\le m\le0.9N$. Take on each side the hole endpoint on
the side of its exact continuation. Each displacement from
the continuation to this endpoint is $<0.020/m^2$ for large
$N$. We show no other hole removes that endpoint.

* If a hole at $l/n$, $n\le N$, removed the endpoint, then
  $n^2|x_*-l/n|<0.266+0.020/0.8^2<1/2$, since both radii
  are below $0.266/n^2$. Thus this rational must be a
  convergent of the exact arm. No later convergent is tested,
  since the next digit is 3.
* For a convergent with $n\le m/284$, the original margin
  is $>8\cdot10^{-7}/n^2>0.020/m^2$. In detail use
  the noncentral height bound $q-1/50000$ on the
  [accepted pairs](../2026-12-29-tangencies/period.md#guaranteeing-a-high-center).
  The excess in the form over 1 is at least
  $q/(q-1/50000)-1$. The derivative of $u(q\mp u)$ has
  magnitude at most $5.3$ up to $u=1/(2n^2)$. For a point
  farther away the radius bound alone suffices. These estimates
  give the stated margin at both $q$.
* Any remaining earlier convergent is followed by a 1 or 2,
  since the nine final digits have continuants 393 and 284.
  Both its backward ratio and forward tail are at most $0.8$
  (at least two digits on the backward side for large $N$).
  Thus the scaled distance from its center is at least
  $1/3.6$, whereas $n^2\alpha_n\le0.245$ for $n$ sufficiently
  large. The margin is larger than $0.020/m^2$ in actual
  distance.

Therefore these two endpoints contribute to $\rho_N$.

Here are details ensuring that the prescribed segment occurs
often at **every** large order, with the indicated denominators.
Use a fixed infinite marked path from an accepted entrance
passing through this segment sufficiently far from the entrance.
This is possible by strong connectivity and inserting cycles.
In the decorated graph cut it at a vertex well before the
segment, after the entry. Insert arbitrary paths $v$ from the
decorated entry state to this vertex in place of the earlier
intervening path. The decoration retains the prescribed suffix
and future, and the marked cut need not itself be a decorated
vertex. Denote the fixed emitted word between this vertex and
the marked cut by $Z$ on the arm counted by renewal, and the
fixed entry word by $P_*$. We may make $Z$ as long as needed.
If the charts use opposite arm conventions this makes no
difference since the two denominators at the cut agree.

Then exactly
$$
            m^{-2}=\ell_Z |F_{P_*v}'(F_Z(0))| .
$$
Replace $F_Z(0)$ by the value of the chosen infinite continuation
at the vertex, at logarithmic cost at most $2\ell_Z$.
Fix $Z$ long enough for a nonempty smaller window strictly
inside $[0.8,0.9]$ for $m/N$ even with this error. Formula
(9) of [the count](law.md), with a nonzero smooth lower bump
and $L=\log(\ell_Z/r)$, gives $\gg r^{-\delta}$ such paths.
They have bounded multiplicity per candidate: the fraction
determines at most two finite expansions of its arm, and
the other fraction is prescribed as well. The two emitted
words determine the paired path and the remaining decoration
choices are bounded. This proves $\rho([0,1])>0$.

## 4. Support and the median

Take $0<\lambda<1$. Endpoints visible at order $N$ stay visible
at order $\lambda N$ if $m\le\lambda N$ since holes are only
discarded. The same contact remains in the normalized window
by (15). Passing to the limit on intervals $I\subset(0,\lambda)$
gives
$$
                    \rho(I)\le\lambda^{2\delta}\rho(I/\lambda).
                                                               \tag{19}
$$
For the density $f$ this gives
$f(\lambda z)\le\lambda^{2\delta-1} f(z)$ for almost every
$z\in(0,1)$, at each fixed $\lambda$. By Fubini, for a.e.
$0<y<z<1$ we have $y^{1-2\delta}f(y)\le z^{1-2\delta}f(z)$.
Thus the weighted density has a nondecreasing version.
Together with boundedness, nonzero mass and the lower cutoff
this proves the asserted support, lower bound and uniqueness
of the median.
