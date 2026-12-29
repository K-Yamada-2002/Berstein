# Bounded multiplicity up to an arbitrarily small power

Let $f(u,v)=a u^2+buv+c v^2$ be a fixed integral binary
quadratic form with $\Delta=b^2-4ac\ne0$. For every fixed
$C>0,\varepsilon>0$ and every integer $M>0$, the number of
positive coprime pairs $(u,v)$ satisfying
$$
           f(u,v)=M,\qquad \max(u,v)\le C\sqrt M                 \tag{1}
$$
is $O_{f,C,\varepsilon}(M^\varepsilon)$.

For a prime power $p^e$ exactly dividing $M$, use either $v$
as a unit and record $u/v$ modulo $p^e$, or $u$ as a unit and
record $v/u$. Specify the chart too. The possible residues are
roots of $aX^2+bX+c$ or its reversal. We give bounds independent
of $e$ for these counts.

In the first chart if $a=0$ then $b\ne0$ and the bound is
$p^{v_p(b)}$. Otherwise each root gives a square root of
$\Delta$ via $2aX+b$, with fibers of size at most $p^{v_p(2a)}$.
If $e\le v_p(\Delta)$ the trivial bound $p^{v_p(\Delta)}$
suffices. Otherwise square roots are possible only when
$v_p(\Delta)=2h$ is even. After division by $p^h$ one needs
a unit square root modulo $p^{e-2h}$ and has $p^h$ further
lifts. There are at most two such unit roots at odd primes
and four at 2. Indeed given one unit root $z$, the difference
and sum of another and $z$ multiply to zero modulo that
power. One factor is a unit at odd primes. At 2 one factor
has valuation at most one. The other chart works with $a,c$
interchanged. Thus outside finitely many primes there are at
most four choices including the chart, and each exceptional
prime contributes a fixed factor. The total number of records
is $O_f(4^{\omega(M)})=O_{f,\varepsilon}(M^\varepsilon)$ by
absorbing the factor four at each sufficiently large prime.

For two pairs with the same record the cross determinant is
a multiple of each $p^e$, hence of $M$. Distinct primitive
positive pairs have different directions, so this determinant
has absolute value at least $M$. By (1) the sine of the angle
between them is at least $1/(2C^2)$. Only boundedly many such
directions fit in the quadrant. This proves the claim, including
$M=1$ with the empty record.

In [the rational construction](construction.md#two-choices-at-the-far-end)
use $f(u,v)=(u,v)V(u,v)^{\mathsf T}$. Its discriminant is
$k^2-4\det V$. At a fixed $r$ and a fixed join, equation (2)
fixes $D$ and $M=nD$. The pair $(c_B,d_B)$ is primitive by
unimodularity. Also $d_A\asymp d_B$ by the fixed residual,
and $D\asymp d_A d_B$ by the fixed $U$. Thus (1) applies.
The pair specifies the reversed finite continued fraction of
$B$ and allows at most two digit words by the Euclidean algorithm.
The matrix relation determines $[A]$ once $B$ is specified,
and distinct words have distinct maps by the digit separation
and contraction on $J$. The primary label sequence is read
uniquely by first-digit separation. Thus the number of return
paths giving the same height, for any one fixed join, is
$O_\varepsilon(D^\varepsilon)$. This argument also works if
a deterministic graph is read on $B$ itself, with one paired
lift chosen per label.

The condition $\Delta\ne0$ is used here. In the
[square examples](../2026-12-29-transpose/README.md) there can
instead be large classes of equal heights. Those classes allow
many choices at every stage of one fixed-height construction.
