# The uniform threshold is sharp

For $\theta<2/3$ [the arithmetic bound (6)](arithmetic.md)
saves a fixed positive amount in the exponent uniformly on
$J=[4.1,4.52]$. For $2/3\le\theta<1$ such a saving **with a
common constant and range of scales for all heights** is
impossible even for strict ternary fibers with central digit 3.

Write $T=B_2$, $C=B_{121}$ and $D=B_{22}$. Then
$$
             C-D=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
           \qquad T(C-D)T=-(C-D).
$$
Take
$$
    P_n=1\,2^n\,121\,2^n,\qquad Q_n=1\,2^n\,22\,2^n .
$$
Their matrices $B,H$ have opposite determinant and
$$
        B-H=(-1)^n\begin{pmatrix}1&-1\\2&0\end{pmatrix}.
$$
Use $(a,b;c,d)$ and $(a',b';e',d)$ for the two sets of entries.
The common continuant $d$ is odd, by the initial row $(1,1)$
and appending 2s on the second arm, and it increases to infinity.
Define
$$
             t_n=3+(b+b')/d,\qquad R_n=d^{-2}.
$$
Modulo $d$ both $b,b'$ are units, and $bc+b'e'\equiv0$.
Thus $\gcd(b+b',d)=1$ since $c-e'=\pm2$. The reduced denominator
is exactly $d$. Both fractions tend to $F_1(\sqrt2-1)=1/\sqrt2$,
so $t_n\to 3+\sqrt2$.

For every $|t-t_n|\le d^{-3}$ use the central reflection $G$
at $t$ with $j=3$. At $t=t_n$, $L=B^{-1}G H$ has upper right
entry zero. Its lower right and upper left entries equal one,
and its lower left entry equals $(e'-c)/d$. Changing $t$ in
the indicated range perturbs each entry by $O(d^{-1})$, since
$\|B^{-1}\|,\|H\|=O(d)$. Hence
$$
                  \|L-I\|\asymp d^{-1},
$$
using (2) for the lower bound. For large $n$ all old noncentral
digits are 1 and 2, so the [finite test](criterion.md) passes.
Every such $t$ is in $(4.40,4.42)$. Applying (16) and changing
the lower radius by a fixed factor gives a single point
$p=p(t,n)$ with
$$
           N_r(F_t^\circ\cap B(p,R_n))\gg (R_n/r)^{d(t)}
                   \qquad R_n^{3/2}\le r\le R_n .               \tag{17}
$$
The constant is uniform. In this range of heights there is no
digit 4 in $X_t$. Indeed a 4 next to a 1 is impossible by the
height at the 4. Each fraction beside a 4 is therefore at least
$2/9$ if it starts with another 4 and at least $1/4$ otherwise.
The height would be at least $4+4/9>4.42$. Thus also the safe
words used in (16) are ternary, since they can be padded with
twos into $X_t$. The limsup construction uses the same alphabet.

This proves sharpness of the **uniform** transition. Moreover
a local bound $C q^\alpha(R/r)^{d(t)-\eta}$ for reduced
rational heights with common $C,\alpha,\eta$ must have
$\alpha\ge\eta$, by taking $t=t_n,\ r=d^{-3}$. Equality of
the powers is obtained in (5) for some $\eta>0$. The construction
allows the height to vary with $n$. No one rational height can
have full Assouad dimension, and this argument gives no fixed
irrational example at $\theta=2/3$ either.
