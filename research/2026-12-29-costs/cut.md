# Cutting when the backward error first reaches constant size

## Conditions

Use $F_d(z)=1/(d+z)$ for $d=1,2,3$ and write the same letter
$A$ for a word and its integer matrix, composed with the first
digit on the outside. Put
$$
 A=\begin{pmatrix}a_A&b_A\\ c_A&d_A\end{pmatrix},\quad
 x_A=b_A/d_A,\quad r_A=c_A/d_A,\quad \ell_A=d_A^{-2}.
$$
The empty word has matrix $I$. In particular $r_A=x_{A^*}$ for
the reversed word. Write $\lVert\cdot\rVert$ for the largest
absolute entry. All comparisons allow fixed multiplicative constants.
The unit for a cylinder is $\ell_A$. On $[0,1]$ the magnitude of
the derivative of $F_A$ is between $\ell_A/4$ and $\ell_A$,
and $\ell_U\ell_V/4\le\ell_{UV}\le\ell_U\ell_V$.

Fix a rational matrix
$$
 C=\begin{pmatrix}\sigma&c\\0&1\end{pmatrix},
 \qquad \sigma=\pm1,
$$
and a finite set of rational invertible matrices $F$ of determinant
$\pm1$. The matrices are actual lifts, so include both signs
if desired. Let $G=C+O(R)$ have determinant $\sigma$, with
$R\to0^+$. For $u\to0^+$ consider nonempty word pairs $A,B$ with
$$
             H=B^{-1}G A,\qquad
             \lVert H-F\rVert\le C_1 u,\qquad C A\ne B F.       \tag{1}
$$
In particular $\det H=\det F$ for small $u$. The inequality
of matrices on the right is essential. It excludes simply
following a correspondence already exact at the base.
The constants permit arbitrary fixed $C_1$. Fixing determinant
gives an equivalent distance to any nonsingular local projective
chart on a neighborhood of the specified lift.

## Cut lemma

Every pair in (1) satisfies
$$
                     s=\ell_A\asymp\ell_B\ll R u.               \tag{2}
$$
There are decompositions $A=P L,\ B=Q M$ such that
$$
 \ell_M=v\asymp\ell_L\ll u,\qquad
 p=\ell_P\asymp\ell_Q\asymp s/v\ll R,\qquad
 D=M F L^{-1}\in\mathcal D,                                   \tag{3}
$$
for a fixed **finite** set $\mathcal D$. In particular $p\gg s/u$.
Define
$$
              E=Q^{-1}G P-D .
$$
Then for some real $\lambda$,
$$
 E=\lambda\binom{x_M}{1}(1,-x_L)+O(u),\quad
 |\lambda|\asymp1,\quad
 |\det E|\ll u^2.                                             \tag{4}
$$

**Proof.** From $GA=BH$ and boundedness of the four maps
$G,H,G^{-1},H^{-1}$, the bottom right entries $d_A,d_B$ are
comparable. In fact they are the respective matrix norms.
Consider $M(HF^{-1})M^{-1}$ for successively longer suffixes
$M$ of $B$. At the empty suffix the distance to $I$ is $O(u)$.
At the full word the matrix is
$$
                 (G C^{-1})(C A F^{-1} B^{-1}).
$$
The second factor belongs to a fixed rational lattice, and by
(1) differs from $I$. Thus the product is bounded away from
$I$, since $G C^{-1}=I+O(R)$. Stop upon first attaining a
small fixed distance. One more digit on the left changes
the norm of the difference by at most a constant factor by
conjugation. Consequently
$$
       K=M(H F^{-1})M^{-1},\qquad
       \lVert K-I\rVert\asymp1,\qquad v\ll u .
$$
The last bound uses $\lVert M^{-1}\rVert=\lVert M\rVert=v^{-1/2}$.
Take a suffix $L$ of $A$ of comparable scale to $v$, by stopping
at the first crossing, or taking all of $A$ if necessary.
The one-digit ratios are bounded below and the two full
scales are comparable. This gives $p\asymp \ell_Q\asymp s/v$.

The matrix $\widetilde D=Q^{-1}G P=M H L^{-1}$ is bounded.
For clarity, $|G(x_A)-x_B|\ll s$ by taking the cross determinant
of the second columns of $G A$ and $B$, since $GA=BH$.
The bottom entries are comparable to $s^{-1/2}$ in absolute
value. Removing $L,M$ changes the two fractions by $O(p)$.
When $p$ is small the first columns of $P,Q$ have slopes
within $O(p)$ of their second columns, since $c_P,c_Q$
are comparable to $p^{-1/2}$. Hence every cross determinant
between a column of $G P$ and one of $Q$ is bounded. When $p$
is bounded below there is nothing to prove. Now $K\in{\rm SL}_2$
is bounded, so $D=K^{-1}\widetilde D$ is bounded as well.
Its denominator divides a fixed common denominator of the
allowed matrices $F$, proving the finiteness.

Since $E=(K-I)D=M(H-F)L^{-1}$, its norm is comparable to one
and $|\det E|\ll u^2$. Write
$$
 M=d_M\binom{x_M}{1}(r_M,1)+O(1/d_M),\qquad
 L^{-1}=(\det L)d_L\binom{1}{-r_L}(1,-x_L)+O(1/d_L).
$$
Terms containing any error after multiplying through $H-F$
are $O(u)$, giving (4). The coefficient of the displayed
rank-one term is comparable to one by the norm bound.

If $p/R$ could tend to infinity, then $E$ would be within
$O(R/p)=o(1)$ of the rational matrix $Q^{-1} C P-D$.
These rational matrices would be bounded and of bounded
denominator. But $E_{11}/E_{21}=x_M+O(u)$ by (4), and $x_M$
can only accumulate on the compact set of infinite ternary
continued fractions since $v\to0$. No such limit is rational.
This contradiction proves $p\ll R$, completing (2)–(4).

## Moving one coefficient

For $|\alpha|,|\gamma|\le C_2 R$ fixed let $|\tau|\le C_2 R$ vary and
$$
  G(\tau)=
 \frac{1}{\sqrt{|\sigma+\alpha-\gamma(c+\tau)|}}
       \begin{pmatrix}\sigma+\alpha&c+\tau\\\gamma&1\end{pmatrix}.
$$
For fixed $P,Q,D$ occurring in the cut lemma all possible $\tau$
are in **one interval of length $O(p u^2)$**. The same $P,Q,D$
then determine $x_L,x_M$ to $O(u)$. In particular if $s\asymp R u$,
there are $O(1)$ possible pairs of suffixes.

Indeed the derivative of $G$ in $\tau$ is
$N+O(R)$ with $N_{12}=1$ and other entries zero. Hence
$$
 E'=(\det Q)d_Qd_P\binom{1}{-r_Q}(r_P,1)+O(R/p).
$$
At any admissible parameter the derivative of $\det E$ has
absolute value comparable to $1/p$. Its leading term up to
sign has magnitude
$$
 |\lambda|d_Pd_Q(1+x_M r_Q)(1+x_L r_P)
$$
by (4), and the error is $O((R+u)/p)$. On the entire parameter
interval $\det E$ is a constant minus
$\operatorname{tr}(\operatorname{adj}(D)Q^{-1}G P)$, since
$\det(Q^{-1}G P)$ is constant. Thus its derivative varies
by only $O(R/p)$ on the whole interval. This proves the length
bound, by (4). The matrices $E$ at the admitted parameters vary
by $O(u^2)$, so the two fractions are determined to $O(u)$.
If $s\asymp R u$, then $p\asymp R,\ v\asymp u$.
There are only boundedly many words of scale comparable to $u$
whose fraction lies in an interval of length $O(u)$. Indeed stop
at the first crossing of the largest scale in that range. The
cylinders on $J=[1/4,4/5]$ are disjoint and of comparable length,
$x_L$ is within $O(u)$ of its cylinder and each extension has
bounded length. The same holds for $M$.

If $G$ is fixed there is no need to differentiate for this last
assertion. Equation (4) suffices.
