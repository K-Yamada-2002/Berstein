# The integer restriction on a faster correction

Keep [the rational matrices](cut.md), now with $G=C+\tau N$
and $\tau\to0$. Thus only the upper right entry changes.
In this case every nontrivial return additionally satisfies
$$
                              s\ll u^2.                         \tag{12}
$$
In fact consider $E(t)=B^{-1}(C+tN)A-F$. The determinant is
an affine function of $t$ since the direction
$W=B^{-1}N A$ has rank one. Both coefficients are on a fixed
rational grid and $\lVert W\rVert=d_A d_B\asymp1/s$.
At $\tau$, the determinant is $O(u^2)$ and its slope $m$
is $O(u/s)$ by the cofactor formula.

If $m=0$, the constant is zero for small $u$. Then the line
$F^{-1}E(t)$ consists of traceless singular matrices since its
translate by $I$ has determinant one. It lies in a line
through zero. To check this, conjugate its nonzero direction
to a strictly upper triangular matrix. For the determinant to
vanish identically, the bottom left entry must be zero, and
then both diagonal entries are zero too. Thus $E(t_*)=0$
for some $t_*$ within $O(su)$ of $\tau$. But $C+t_* N=B F A^{-1}$
lies on a fixed rational grid, so $t_*=0$ for small parameters.
This is exactly the trivial correspondence excluded by (1).

For $m\ne0$ let $t_*$ be the root. Then
$$
 |\tau-t_*|\ll u^2/|m|,\qquad
 \operatorname{den}(t_*)\ll |m|,\qquad
 \lVert E(t_*)\rVert\ll u+\frac{u^2}{s |m|}.
$$
The matrix $E(t_*)$ cannot be zero by the same rational-grid
argument, since $|m|$ is bounded below by a fixed positive
number. Its norm is at least a constant times $1/|m|$.
Multiplying through proves $1\ll u |m|+u^2/s\ll u^2/s$.

In particular a strict improvement $u=o(R)$ cannot use the
fastest geometric scale $s\asymp R u$ on any of these lines.
For rational $\tau$ of denominator $n$ the entries of
$E(\tau)$ have denominator dividing a fixed multiple of $n$.
A nonzero error must be $\gg 1/n$ regardless of the lengths.
If $u=O(1/n)$ with $n\to\infty$, $\det E(\tau)=0$ since
this determinant, too, is affine in $t$. The error after
multiplication by $F^{-1}$ is nilpotent.

In the diagonal setting take $F=I$ and $\tau=1/n$.
The error is at least $1/n$ in the stated entry norm, and
on equality it is $1/n$ times one of the eight nonzero
integer nilpotents of norm one. This conclusion concerns
the determinant-one lift.
