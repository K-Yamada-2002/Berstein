# Three equal Perron heights force a periodic word

An elementary identity for intrinsic spectral generators, 2026-12-25.
No novelty claim is made: we give a self-contained algebraic derivation
from classical continued fractions, not a literature-priority assertion.
This is independent of the interval-search verifier.

For a bilateral positive-integer word $z=(a_i)_{i\in\mathbb Z}$,
write
$$
 A_i=[a_i;a_{i+1},\dots],\quad
 B_i=-[0;a_{i-1},a_{i-2},\dots],\quad
 \lambda_i=A_i-B_i.
$$
Both boundary values are irrational, and $A_i>1$, $-1<B_i<0$.

**Proposition 1.** If three distinct positions have exactly the
same Perron height, the entire bilateral word is periodic. Equivalently,
every nonperiodic bilateral word takes each Perron height at most twice.
In particular, the repeated height in the three-position case is the
irrational square root of a positive rational.

**Proposition 2.** If two distinct positions have the same
**rational** Perron height $t$, both arms of the bilateral word are
eventually periodic. The word itself cannot be periodic. If in
addition the global Markov height is $t$, both tail limsups are
strictly below $t$: this witness has a genuine positive margin between
the marked height and the height in each infinite direction.
These statements concern individual witnesses, not whether $t$ belongs
to $M\setminus L$; different witnesses can have different return
properties.

## Shift matrices and distinct denominator slopes

Translate the first occurrence to position 0 and write
$A=A_0,B=B_0,t=A-B>0$. Each forward step is the same fractional-linear
map on both endpoints,
$$
 (A_{i+1},B_{i+1})=
 \left(\frac{1}{A_i-a_i},\frac{1}{B_i-a_i}\right).
$$
Indeed the negative backward tail also satisfies
$B_{i+1}=-1/(a_i-B_i)$. Let
$$
 S_k=\begin{pmatrix}0&1\\1&-k\end{pmatrix},
 \qquad T_k=S_k^{-1}=\begin{pmatrix}k&1\\1&0\end{pmatrix}.
$$
For $j\ne0$, define an integral unimodular matrix $G_j$
with bottom row $(c_j,d_j)$ by
$$
 G_j=S_{a_{j-1}}\cdots S_{a_0}\quad(j>0),\qquad
 G_{-m}=T_{a_{-m}}\cdots T_{a_{-1}}\quad(m>0).
$$
These matrices act on $A,B$ to give $A_j,B_j$, with determinant
$\sigma_j=(-1)^j$.

We will use the fact that all the rational slopes
$r_j=d_j/c_j$ for $j\ne0$ are defined and pairwise distinct.
For a forward shift $j\ge1$, write the standard convergent numerators
and denominators of $[a_0;a_1,\ldots]$ as $p_n,q_n$, with the
conventions $p_{-1}=1,q_{-1}=0$. Then
$$
 T_{a_0}\cdots T_{a_{j-1}}=
 \begin{pmatrix}p_{j-1}&p_{j-2}\\q_{j-1}&q_{j-2}\end{pmatrix}.
$$
Since $G_j$ is its inverse,
$(c_j,d_j)$ is $(-q_{j-1},p_{j-1})$ up to a nonzero common sign.
Thus
$$ r_j=-[a_0;\ldots,a_{j-1}]<0. $$
For a backward shift $-m$, use the symmetry of each $T_k$:
$G_{-m}$ is the transpose of
$T_{a_{-1}}\cdots T_{a_{-m}}$.
With the analogous convergents $P_n,Q_n$ of
$[a_{-1};a_{-2},\ldots]$,
$(c_{-m},d_{-m})=(P_{m-2},Q_{m-2})$.
For $m=1$ this is $(1,0)$; otherwise both are positive and
$$
 r_{-1}=0,\qquad
 r_{-m}=[0;a_{-1},\ldots,a_{-m+1}]>0\quad(m>1).
$$
Every continued-fraction convergent of a fixed infinite positive-digit
sequence is distinct. For clarity, the denominator recurrence
$q_n=a_nq_{n-1}+q_{n-2}$ with $q_{-1}=0,q_0=1$ is strictly
increasing after $n=1$; the only possible equal denominators at
$n=0,1$ occur when $a_1=1$, and their numerators are then
$a_0$ and $a_0+1$, different. Consecutive convergents are reduced
by the determinant identity, so strictly larger later denominators
exclude repetitions. The same argument applies to the backward list
and taking positive reciprocals preserves distinctness (its initial
0 is separate). Finally, the forward slopes are negative and
backward slopes nonnegative. This proves distinctness, including
digits equal to 1.

## Equal heights and periodicity

For any fractional-linear map $G=(a\,b;c\,d)$,
the difference formula gives
$$
 G(A)-G(B)=\frac{\det G\,(A-B)}{(cA+d)(cB+d)}.
$$
The denominators in our endpoint maps cannot vanish, because
both are finite irrational complete quotients or negative backward
tails. Also $A_j-B_j>0$, so necessarily the sign of their denominator
product is $\sigma_j$. If $\lambda_j=t$ then
$(c_jA+d_j)(c_jB+d_j)=\sigma_j$. Substituting
$B=A-t$ and dividing by $c_j^2$ gives the monic quadratic
$$
 A^2+(2r_j-t)A+r_j(r_j-t)-\frac{\sigma_j}{c_j^2}=0.\tag{1}
$$

Suppose there are two more distinct occurrences $j,k$. Their slopes
are distinct by the preceding calculation. Subtracting the two
equations (1) gives
$$
 2(r_j-r_k)A=(r_j-r_k)(t-r_j-r_k)
                 +\frac{\sigma_j}{c_j^2}-\frac{\sigma_k}{c_k^2}.
$$
Hence $A=t/2+Q$ with $Q\in\mathbb Q$, and $B=-t/2+Q$.
Substituting in (1) now gives
$$
 t^2/4=(Q+r_j)^2-\frac{\sigma_j}{c_j^2}\in\mathbb Q.
$$
The irrationality of $A$ rules out rational $t$, so $t$ is quadratic
irrational. Its nontrivial field conjugate is $-t$, and the conjugate
of $A$ is exactly $B$. Thus $A>1$ has conjugate strictly between
-1 and 0: it is a reduced quadratic irrational. By the
classical Galois criterion for continued fractions, its continued
fraction is purely periodic. If its forward period is $\ell$, the
rational fractional-linear $G_\ell$ fixes $A$. Conjugating fixes
$B$ as well. The pair of complete quotient and negative backward
tail uniquely specifies the two one-sided CF digit sequences.
Therefore $\sigma^\ell z=z$ (here $\sigma$ is the shift), proving
periodicity of the entire bilateral word.

No bounded-alphabet or maximality assumption was used.

## Rational equal heights and strict tail margin

If just two positions have equal **rational** height $t$, equation
(1) is already a monic quadratic over $\mathbb Q$.
The irrational $A$ must be quadratic of degree two, and
$B=A-t$ is quadratic in the same field.
Lagrange's theorem on quadratic irrationals implies that both
continued fractions (for $A$ and $-B>0$) are eventually periodic,
so both infinite directions of the bilateral word have periodic
tails. It cannot be periodic as a bilateral word: a purely periodic
complete quotient and the negative backward tail are the two distinct
fixed points of the period shift matrix. This matrix is not scalar (it
is the inverse of a nonempty product of the positive CF digit matrices,
with a nonzero off-diagonal entry). Its fixed-point polynomial is thus
a nonzero rational-coefficient quadratic, and the two irrational
endpoints are conjugate. Their difference is irrational. In particular
every Perron height of any periodic bilateral word is irrational.

Far out in either eventually periodic tail, at each phase the height
converges to the corresponding local height of that purely periodic
bilateral word. The finitely many phase limits are all irrational.
If the global height is the rational $t$, they are at most $t$
and none equals $t$. Their finite maximum is strictly below $t$.
This proves the claimed strict margin in both directions.

The case of a **single** occurrence of a rational marked height is
not covered by this argument: its two infinite tails need not be
eventually periodic.

## Correlated inequality for finite-window diagnostics

The same exact identity can be used without assuming equality at the
other site. Put $U=A+B$ and $T=A-B=\lambda_0>0$. Then
$$
 \lambda_j\le T
 \quad\Longleftrightarrow\quad
 \sigma_j\big[(c_j U+2d_j)^2-c_j^2T^2\big]\ge4.
$$
This holds for any actual bilateral word. The denominators have the
required sign as proved above. A finite window and its two free
exterior CF hulls bound $U,T$ jointly. For a marked-height band
$T\in[a,b]$, each visible rival thus bounds the same scalar $U$
by a rational convergent and square root, which can all be
intersected before any further extension. A failed necessary
intersection excludes that finite-window family, not the whole
spectrum unless every family is excluded. This is a separate
finite-outer-search acceleration; the exact propositions do not
depend on it.
