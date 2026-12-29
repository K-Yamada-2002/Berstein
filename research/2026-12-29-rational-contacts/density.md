# A density criterion on one sequence of determinant graphs

In the [same setting](scales.md), take a vertex $i$ and put $K=K_i$.
Work on $G=\operatorname{SL}_2(\mathbb R)$ near the identity,
acting projectively. Let
$$
 B_R=\{g\in G:\max_{i,j}|g_{ij}-I_{ij}|\le R\},\qquad
 C=\{g:g(K)\cap K\ne\varnothing\}.
$$
Take $0<R<1/8$ throughout. In particular all maps are regular on a
common neighborhood of $[0,1]$. The radius is fixed unless a moving
radius is specified. Let
$$
 \mathcal H_m=\{M/m^2:M\text{ primitive integral},\ \det M=m^4\}.
$$
Count matrices in $B_R$ with equal weights, without quotienting
further. Given $0<\rho<1/2$ initially, test a matrix as follows.

* Stop each outward digit word on first attaining
  $d_U^{-2}\le m^{-\rho}$ on that side. Accept if, for some
  two stopped prefixes from $i$, one has
  $g(F_U J)\cap F_V J\ne\varnothing$ with
  $J=[1/4,4/5]$.
* Alternatively, test **exact** membership in $C$ by the
  [finite graph](decision.md).

Write $D_m(R)$ and $D_m^\infty(R)$ for the proportions rejected
by these tests, in order. Then, for some $\zeta>0$,
$$
     D_m(R)=\frac{\mu(B_R\setminus C)}{\mu(B_R)}
              +O_R(m^{-\zeta}),\qquad D_m(R)\le D_m^\infty(R), \tag{5}
$$
where $\mu$ is Haar volume. We make no assertion that the
first estimate applies to the exact test.
A [second moment calculation](spacing.md) will extend (5) to some
$\rho>4/3$ and estimate the number of passing prefix pairs.

**Criterion.** Each of the following is equivalent to the
[transfer hypothesis (H)](../2026-12-28-boundary-fibers/criterion.md).

1. For some fixed $0<R<1/8$ one has $\liminf_m D_m(R)=0$.
2. For some such $R$ one has $\liminf_m D_m^\infty(R)=0$.
3. Either condition with $m$ restricted to any one chosen unbounded
   subsequence, including just powers of two.

Indeed (H) gives a closed box of contact at identity by the linked
equivalence. Our graph has a 1 loop as well, by the absence of
binary bans. So both proportions vanish there whenever defined.
Conversely a zero lower limit implies zero volume of the displacing
part. The contact set is closed by compactness and the box is
the closure of its interior. Thus the entire box gives contact,
which implies (H). In particular if (H) fails, **every fixed box**
has a positive proportion of failures for both tests at all large
orders. Both criteria use cardinalities. Neither follows from the
existence of many isolated successful matrices.

## Counting the rational matrices

Let $\Gamma=\operatorname{SL}_2(\mathbb Z)$ and normalize Haar
measure to give $\Gamma\backslash G$ volume 1. Use
$a_m=\operatorname{diag}(m^{-2},m^2)$. By integral row and column
reduction
$$
      \mathcal H_m=\Gamma a_m\Gamma,\qquad
                   L_m=\#(\Gamma\backslash\Gamma a_m\Gamma).
$$
The reductions to $\operatorname{diag}(1,m^4)$ can use determinant
one operations. If both factors have determinant $-1$, insert the
diagonal sign change on both sides. In particular $L_m\ge m^4$
by the distinct left cosets of $a_m$ times upper translations by
$0,\ldots,m^4-1$.

For $f$ smooth supported in a fixed compact set of $G$,
$$
     L_m^{-1}\sum_{g\in\mathcal H_m} f(g)
         =\int_G f\,d\mu+ O(m^{-1+o(1)}\|f\|_{H^2}).            \tag{6}
$$
We detail the external input. Apply
[Clozel, Oh and Ullmo, Theorem 1.1 and its preceding formula for the spherical function](https://bpb-us-w2.wpmucdn.com/campuspress.yale.edu/dist/5/5177/files/2025/11/hecke.pdf#page=2)
to $\mathrm{SL}_2$ over $\mathbb Q$ and this congruence subgroup.
The group is split, simply connected, almost simple, noncompact
at infinity and of rational and local rank one. The positive
root at $p$ has absolute value $p^{4v_p(m)}$ on $a_m$ up to
inversion. With the singleton root system in that theorem,
the norm of the normalized Hecke average on mean-zero $L^2$
is at most
$$
        \prod_{p\mid m}p^{-v_p(m)}(1+4v_p(m))^{1/2}
                                      = m^{-1+o(1)} .
$$
For the last equality, for every $\epsilon>0$ absorb the factors
for all large primes into $p^{\epsilon v_p(m)}$ and use a
constant times this bound at the finitely many other primes.

Periodize $f$ by summing its left translates on the quotient.
The integral is unchanged. Its Sobolev norm through order two
is $O(\|f\|_{H^2})$ by bounded overlap of the compact support,
using derivatives of the right action. The Hecke operator
commutes with these derivatives, so subtracting the integral
from the result gives the same $m^{-1+o(1)}$ bound in $H^2$.
Each positive-order derivative has mean zero by right
invariance. Sobolev embedding on a fixed chart about the
identity coset, of dimension three, bounds evaluation there.
The value of the original average there is exactly the left
side of (6), proving it. This uses the operator estimate only,
with no assumption of optimal spectral decay.

## Why the finite-depth count converges even for a thick boundary

Set $h=m^{-\rho}$. Use matrix neighborhoods inside $G$.
The accepted set $A_h$ of real projectivities in a slightly
larger box obeys there, for some fixed positive constants,
$$
                      C_{c h}\subset A_h\subset C_{C_1 h} ,
$$
where the subscript denotes an outer neighborhood and $C$
itself includes all contacts. Indeed $K_j$ for every state
lies uniformly in the interior of $J$, by applying two digits
to $J$ and using the strict gaps. Each stopped cylinder has
width comparable to $h$, since a single step multiplies a
denominator by at most four. An actual contact remains in
the two hulls after a matrix change of at most $c h$.
Conversely a hull meeting gives an actual pair to within
$O(h)$ in the image, so a translation of that order gives
a contact. The latter uses the live graph.

There is some $s<1$ for which
$$
                  \mu(B_R\cap(C_r\setminus C))=O(r^{1-s})       \tag{7}
$$
as $r\downarrow0$. To see this, use the chart
$g(x)=A x/(1+D x)+u$ near the box. Its parameters have bounded
Jacobian in both directions, $A>0$ is bounded away from zero
and all denominators on $[0,1]$ have a positive uniform lower
bound. At fixed $A,D$ the allowed translations form the compact
set $K-Ap_D(K)$. Apply the
[local gap estimate (3)](../2026-12-28-chambers/local.md#local-stability-in-measure)
to this set on a bounded range of $u$. The two derivative bounds
are uniform and $2d>1$, giving $O(r^{1-s})$ length outside
the set but within $O(r)$ of it. Matrix changes of size $r$
move the values by $O(r)$, proving (7) by integration.
Likewise the volume in an $r$-collar of the box boundary is
$O(r)$ by its finitely many smooth faces. The last assertion
also follows directly in coordinates $g_{11},g_{12},g_{21}$
where $g_{22}=(1+g_{12}g_{21})/g_{11}$.

For an upper estimate use a smooth function equal to one on
$B_R\cap A_h$ and supported on the $O(h)$-enlargement of the
box within $C_{O(h)}$. For a lower estimate use one supported
in $B_R\cap C_{c h}$ and equal to one on the true contacts
inside the box outside a boundary collar of width $O(h)$.
Both can take values in $[0,1]$ with $H^2$ norm $O(h^{-2})$.
For example convolve the indicator of a slightly enlarged
or contracted box intersected with an outer neighborhood of
$C$, with a smooth probability kernel of radius much smaller
than $ch$ in the three local coordinates. In the lower
estimate enlarge $C$ too, taking a radius less than $ch/2$
and adjusting for the chart. The volume errors are
$O(h^{1-s})$ by (7). This avoids assuming that $\partial C$
has measure zero. By (6) the normalized accepted count differs
from $\mu(C\cap B_R)$ by
$$
                       O(h^{1-s}+m^{-1+o(1)}h^{-2}).
$$
The same estimate holds for the total count with $\mu(B_R)$.
This proves (5) with any
$\zeta<\min(\rho(1-s),1-2\rho)$, and gives nonempty samples
for all sufficiently large $m$.

## Moving the radius

In fact for small $R$ the [displacement estimate](../2026-12-29-diagonal/applications.md#background-sets-with-no-high-positions)
gives $\mu(B_R\setminus C)=O(R^{3+\omega})$ for some $\omega>0$.
It applies with the same proof for each of the graphs here,
by the diagonal estimate and the uniform local gap bound.
The coefficient and matrix boxes are comparable by fixed factors.
Only small $R$ is needed.

One can sharpen (6), replacing $\|f\|_{H^2}$ by
$(\|f\|_{H^1}\|f\|_{H^2})^{1/2}$. Indeed for the difference
on a chart, smoothly cut off and denoted by $u$, split the
Fourier inversion integral at frequency $T\ge1$. By
Cauchy-Schwarz the two parts are bounded by
$C T^{1/2}\|u\|_{H^1}$ and $C T^{-1/2}\|u\|_{H^2}$ in
dimension three. Use the two Hecke estimates and take
$T$ comparable to $\|f\|_{H^2}/\|f\|_{H^1}$ for $f\ne0$.

Take $R=m^{-\beta}$ with $0<\beta<1/3$ and
$\beta<\rho\le 2/3-\beta$. The upper and lower tests for the
total count and the accepted count have volume errors
$O(R^{2+s} h^{1-s})$. Indeed the translation range is now of
length $O(R)$, giving $O(R^s h^{1-s})$ in each vertical
section by the local version of (7). The parameter area
is $O(R^2)$ and the box collar costs $O(R^2 h)$.
By the convolution construction, derivatives of orders
$j=1,2$ are $O(h^{-j})$ and supported within this volume
bound. To see this, use an enlarging radius for the contacts
greater than twice the smoothing radius in the chart, even in
the lower test. Then away from the box collar the function is
locally constant at every point of $C$, as well as off
$C_{O(h)}$. The $L^2$ norm of the test is $O(R^{3/2})$.
Thus the two Sobolev norms are $O(R^{1+s/2} h^{(1-s)/2-j})$.
Upon division by $\mu(B_R)\asymp R^3$, this gives relative
errors, measured in units of the total box volume,
$$
     O((h/R)^{1-s}+m^{-1+o(1)}R^{-2+s/2}h^{-1-s/2}).
$$
For the spectral term the exponent before $o(1)$ is
$-1+\tfrac32(\rho+\beta)-\tfrac12(1-s)(\rho-\beta)<0$.
Thus in this range one has
$$
                      D_m(m^{-\beta})=O(m^{-\omega'})
$$
for some $\omega'>0$, **without assuming (H)**. This illustrates
why the fixed radius and the unbounded sequence of orders in
the criterion matter. For a shrinking box there is no such
conclusion here about $D_m^\infty$.
