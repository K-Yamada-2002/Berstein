# A necessary rational approximation at each scale

Use $J=[4.1,4.52]$ and the notation of
[the marked fiber](../2026-12-30-lattices/spectrum.md).
Write $s=d(t)$, $z=r/R$ for $0<r\le R$, and
$N=R^{-1/2}$. Let $D_t(e)$ impose both a central error at most
$e$ and a ceiling $t+e$ at all sites. Thus $F_t=D_t(0)$.
Use maximum-norm balls for the pairs and the same notation for
either projection. All constants below can be chosen uniformly
for $t\in J$ unless otherwise specified.

## A small lattice displacement

At a central digit $j$ put $w=t-j$ and
$G=\left(\begin{smallmatrix}-1&w\\0&1\end{smallmatrix}\right)$.
Stop the first arm at its first prefix $P$ with $\ell_P\le R$,
writing $B=B_P=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$
for its continued-fraction matrix. Here $d\asymp N$ and
$\ell_P=d^{-2}$. Fix $R$ sufficiently small.
By [(30)](../2026-12-30-lattices/contacts.md#quantitative-bound-for-projective-maps)
the part of $D_t(e)$ with this prefix and center, $0\le e\le r$,
has covering number at radius $r$ at most
$$
       C z^{-s}\left(\frac{z}{z+D}\right)^\eta,\qquad
       D=d_0(B^{-1}G\mathbb Z^2),                                \tag{1}
$$
for some $\eta>0$. Indeed $G=G^{-1}$, the bottom row of $GB$
is $(c,d)$, and at the larger ceiling $t+e$ both arms belong
to the alphabet $1,\ldots,4$. The cost of changing $d(t+e)$
to $s$ is bounded by [(17)](../2026-12-30-lattices/variation.md).
Each radius-$r$ interval on the first arm determines an interval
of length at most $4r$ on the other arm. Only boundedly many
stopping prefixes meet any given radius-$R$ interval, by
disjoint interiors of intervals of length $\asymp R$.
One can interchange the arms.

For $D$ sufficiently small, by [the definition of $d_0$](../2026-12-30-lattices/drift.md#statement)
there is an integer unimodular matrix
$H=\left(\begin{smallmatrix}a'&b'\\e'&f\end{smallmatrix}\right)$
of determinant $-\det B$ such that
$$
        L=B^{-1} G H,\qquad \|L-I\|=D.
$$
Write $A,A'$ for the top rows of $B,H$ and $C,C'$ for
their bottom rows. Then $C'=CL$ and $f\asymp N$.
In particular
$$
           T=C'-C=(u,v),\quad |T|\ll ND.
$$
If $T=0$ then $A+A'=k C$ for an integer $k$, by the
opposite determinants and primitivity. The upper right entry
of $L$ would have absolute value $d^2|w-k|\ge d^2/10$.
Thus $T\ne0$, whence
$$
                         D\gg N^{-1}.                           \tag{2}
$$
Moreover $m=\det(C,T)$ is nonzero, since $C,C'$ are primitive
with positive last entries. Its size is at most $C_0 N^2 D$.

For $p=\det(A+A',T)$, using $A+A'=w C'+A(I-L)$ gives
$$
                    |mw-p|=|\det(A(I-L),C(I-L))|
                          =|\det(I-L)|\le D^2/2 .               \tag{3}
$$
Here the sign inside the absolute value is immaterial. Thus
there is a **single** positive integer $q=|m|$ satisfying
$$
         q\le C_0 D/R,\qquad \|qt\|_{\mathbb Z}\le D^2/2.
                                                                    \tag{4}
$$
These restrictions do not use the actual second arm.
For a reduced rational $t=p_0/q_0$, one also has
$D\ge1/q_0$ by integrality in units of $1/q_0$ and the exclusion
of $D=0$.

## Uniform local bounds

Define
$$
   \Delta(t,R)=\max\left\{R^{1/2},
       \inf_{q\ge1,\ q\in\mathbb Z}
              \max\big\{q R,\|qt\|_{\mathbb Z}^{1/2}\big\}\right\}.
$$
Then $D\gg\Delta(t,R)$, also when $D$ is bounded below since
$\Delta\le1$. Consequently in every ball of radius $R$,
$$
  N_r\big(D_t(e)\cap B_R\big)
       \ll z^{-s}\min\{1,(z/\Delta(t,R))^\eta\}
                    \qquad (0\le e\le r).                      \tag{5}
$$
For reduced $p_0/q_0$ one can include $1/q_0$ in the maximum
defining $\Delta$. In particular the bound in this case is
$\ll q_0^\eta z^{-s+\eta}$. The estimate extends to all $R\le1$
by increasing the constant, using
[(16)](../2026-12-30-lattices/cover.md#marked-heights) at the
largest scales. Reduce $\eta$ if necessary throughout.

Use $r=R^{1/\theta}$, $\kappa=1/\theta-1$, so $z=R^\kappa$,
and write $a_+=\max(0,a)$. In particular
$$
         \dim_A^\theta F_t
             \le s-\eta(1-1/(2\kappa))_+.                      \tag{6}
$$
For a fixed rational height $\dim_A F_t\le s-\eta$.
For an irrational height of irrationality exponent $\mu$,
$$
         \dim_A^\theta F_t
             \le s-\eta(1-\gamma/\kappa)_+,\qquad
       \gamma=\min\{1/2,(\mu-1)/(\mu+1)\}.                       \tag{7}
$$
At $\mu=\infty$ take $\gamma=1/2$. Indeed for finite $\mu$ and
$\nu>\mu$ use $\|qt\|_{\mathbb Z}\gg_{t,\nu}q^{1-\nu}$ in (4),
giving $D\gg_{t,\nu} R^{(\nu-1)/(\nu+1)}$. Let $\nu\downarrow\mu$.
At a badly approximable height the estimate holds with the
exponent $1/3$ directly in (5). Thus the loss holds for
$\theta<3/4$ whenever $\mu=2$.

Even without this last assumption, for **each** fixed $t$ there
are arbitrarily small $R$ with $\Delta(t,R)\gg R^{1/3}$.
For irrational $t$, take a large convergent denominator $Q$
and $R=Q^{-3/2}$. Then $\|qt\|_{\mathbb Z}>1/(2Q)$ for $0<q<Q$
by the best approximation property of the preceding convergent,
and $qR\ge Q^{-1/2}$ for $q\ge Q$. For rational $t$ use (4)
or the fixed denominator bound. Thus for $\theta<3/4$ the
all-sufficiently-small-$R$ lower estimate in
[(23)](../2026-12-30-lattices/spectrum.md) is impossible at
**any** height, even if one uses all of $F_t$.
This last assertion concerns a sequence of scales and cannot
replace the upper bound at all scales in an Assouad spectrum.
