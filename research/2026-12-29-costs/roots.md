# The rational root on the whole translation line

For $G=C+\tau N$ in the [cut lemma](cut.md), take the
particular cut $(P,Q,L,M,D)$ there. No restrictions on
admissibility beyond ternary words are needed here.
Let $t_*$ be the unique root of
$$
               \det E(t)=0,\qquad E(t)=Q^{-1}(C+tN)P-D .
$$
This is also the root before cutting since
$E(t)=M[B^{-1}(C+tN)A-F]L^{-1}$. We have the simultaneous
bounds, for $n_*=\operatorname{den}(t_*)$,
$$
       |\tau-t_*|\ll p u^2,\qquad
       u^{-1}\ll n_*\ll p^{-1},\qquad
       s/u\ll p\ll\min(R,u).                                    \tag{20}
$$
In particular the integer bound on $s$ is already forced
at the prefix cut, even if $v\ll u$.

Indeed the determinant is affine in $t$, with slope of
magnitude comparable to $1/p$ by
[the derivative calculation](cut.md#moving-one-coefficient).
Both coefficients belong to a fixed rational grid. This proves
existence, the distance bound, and $n_*\ll1/p$.
The matrix $E(t_*)=E(\tau)+O(u^2)$ has rank one, norm
comparable to one, and its bottom left entry is bounded away
from zero. Hence
$$
 E(t_*)=e\binom{w}{1}(1,-z),\qquad
              |w-x_M|+|z-x_L|\ll u,\qquad |e|\asymp 1 .
$$
Here $z,w$ are rational. Both have denominator at least
$c/\sqrt u$. Indeed continue $L,M$ with infinite twos, at
cost $O(u)$ by the cut bound. Irrationals with digits at
most 3 have distance at least $1/(5h^2)$ from any rational
of denominator $h$, by the convergent criterion and complete
quotient formula. Equivalently use the
[finite fraction bound](../2026-12-29-efficiency/lattice.md).

For a fixed positive integer $K$, depending only on the
initial rational data, $K n_* E(t_*)$ is integral. An integral
rank-one matrix is an integral multiple of the outer product
of the two primitive integral directions. Indeed each column
is an integral multiple of the primitive first direction and
the resulting row has the second direction. Thus the bottom
left entry in absolute value is at least
$\operatorname{den}(z)\operatorname{den}(w)\gg1/u$.
This proves (20). In particular $t_*\ne0$ for small $u$.

## Prescribed directions

Write $R=2^{-j}$, $\tau=R\theta$ for a fixed nonzero real
$\theta$ (either sign), $u=R^b$, $b>0$. If $\theta$ is
**algebraic**, returns with
$$
                        s\gg R^\kappa,\qquad \kappa<3b           \tag{21}
$$
are impossible for large $j$ unless $t_*=\tau$ exactly. This exception requires rational $\theta$
and $b\le1$. In fact rational $\theta$ and $b>1$ allow no
nontrivial returns at any scale by [the grid bound](grid.md).

To see this, write $M_0=2^j$, $t_*=k/n_*$ in lowest terms,
$g=\gcd(M_0,n_*)$, $a=M_0 k/g$ and $h=n_*/g$. Then $a/h$ is
reduced, $|a|_2\le g/M_0$, and by (20)
$$
 |a|_2 |h|_2 |\theta-a/h|\ll g p u^2,\qquad
                      h\ll1/(g p).
$$
Use [Ridout's theorem](https://doi.org/10.1112/S0025579300001339),
in the form of [Adamczewski and Bell, Theorem 4.7](https://adamczewski.perso.math.cnrs.fr/Chapter25.pdf#page=14)
with the single prime 2. For every $\epsilon>0$, away from
equality, the left side is $\gg_{\theta,\epsilon}h^{-2-\epsilon}$.
The finitely many exceptions to the unit-constant bound can be
absorbed since $a\ne0$. This implies
$$
                       p^{1+\epsilon}\ll u^2 .
$$
Now $s\ll p u$ proves (21), by taking $\epsilon$ small enough.
For rational $\theta$ one can also use ordinary spacing away
from equality, since the determinant line forces
$|\theta-a/h|\ll M_0 p u^2$ and $h\ll1/p$. The assertion about
the exact exception follows from $n_*\gg1/u$.

For comparison, if the only input is bad approximability of
$\theta$ at the real place, then
$M_0 p u^2\gg h^{-2}\gg p^2$, so
$s\ll u^3/R$. This already excludes $s\asymp u^2$ at every
$b>1$ for every badly approximable direction.

## Fast exceptional sets

At the largest possible geometric scale $s\asymp R u$, every
irrational direction admitting infinitely many returns is
**transcendental** if $b>1/2$. Thus the exact Hausdorff and
packing dimensions in [the fast direction theorem](directions.md)
are unchanged by restricting to transcendental directions.
Removing countably many rationals costs no dimension there.

For the [center approximation (17)](directions.md#a-limsup-set-of-genuine-centers)
itself, any $\lambda>1$ has this exclusion of algebraic
irrationals. Indeed write $a/h=M_0/f(c_W,d_W)$ in lowest terms,
$g=\gcd(M_0,f(c_W,d_W))$. Then $h\asymp M_0/g$ and $|a|_2\le g/M_0$.
Away from equality the same theorem would give
$(g/M_0)^{2+\epsilon}\ll (g/M_0) M_0^{-\lambda}$, impossible
for $\epsilon<\lambda-1$. In family II the denominator before
reduction is odd by primitivity and the form modulo 2. Thus
$h\to\infty$ and even rational directions are excluded for that
family. These exclusions concern dyadic returns or approximations,
not the algebraicity of any point in the original spectra.
