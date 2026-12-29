# A rational height from a rank-one quadratic form

## Blocks

For $w$ on digits $1,2,3$ write $[w]$ for the matrix of $F_w$,
the composition of $F_a(x)=1/(a+x)$ in reading order. Use
$w^*$ for reversal, so $[w^*]=[w]^{\mathsf T}$. Use
$J=[5/19,19/24]$. All digit maps send $J$ into itself with
pairwise disjoint ranges and absolute derivative below 1.
The bottom row $c_w,d_w$ gives
$$
       \ell_w=d_w^{-2},\qquad
       \ell_w/4\le |F_w'(x)|\le\ell_w,\qquad
       \ell_w\le 2^{1-|w|}\quad (x\in[0,1]).
$$
For a word $B$ starting in `11`, `12` or `2` let $Z=\bar B$
replace those first digits by `2`, `3` or `11` respectively.
Then $F_Z=1-F_B$, the bottom rows agree and the determinant
changes sign.

Fix $q=4+p/n$ in lowest terms. For two outward prefixes $A,B$
and a middle word $U$, put
$$
 \begin{aligned}
 H&=[Z]^{-1}\begin{pmatrix}n&-p\\0&n\end{pmatrix}[A],\\
 P&=A U Z^*,\qquad T=A U B^*,\\
 [P]&=\begin{pmatrix}a&b\\c&D\end{pmatrix},\qquad
 \Delta=(b-c)/D,\qquad r=4+\Delta .
 \end{aligned}
$$
The [constant-difference identity](../2026-12-28-traces/proof.md#2-the-exact-difference)
for the free digit $s$ is
$$
                 F_{P s}(x)-F_{P^* s}(x-\Delta)=\Delta.          \tag{1}
$$
The two denominators are identical. The new step is to control
$\Delta$ with **many different** $P$ at once.

Use $V=H[U]$ and $(u,v)=(c_B,d_B)$. The congruence
$$
       \begin{pmatrix}n&-p\\0&n\end{pmatrix}[P]
                                      =[Z]V[Z]^{\mathsf T}
$$
gives
$$
    nD=(u,v)V(u,v)^{\mathsf T},\qquad
    nD(r-q)=\det[Z]\,(V_{12}-V_{21}).                           \tag{2}
$$
For the second identity subtract the off-diagonal entries.
In our choices $\det V=n^2$ and $|V_{12}-V_{21}|=2n$.
The symmetric part has rank one. Thus the denominator depends
on just one linear form in $u,v$.

## The three values

For $q=41/10,43/10$ take
$$
 H=\begin{pmatrix}-7&8\\9&4\end{pmatrix},\quad U=12112,
 \quad V=\begin{pmatrix}21&53\\73&189\end{pmatrix}.
$$
The roles of $A,B$ are $Y,X$ respectively in the
[paired construction](../2026-12-29-tangencies/period.md).
Indeed $Z$ is the complement of $X$, giving the required $H$
from $[X]H=C[Y]$. The symmetric part gives $10D=21(u+3v)^2$,
so $10\mid u+3v$. Consequently
$$
       m=(u+3v)/10=d_{B3}/10,\quad D=210m^2,\qquad
               r=q+\frac{(-1)^{|B|}}{105m^2}.                  \tag{3}
$$
For $q=31/7$ take
$$
 H=\begin{pmatrix}-21&16\\7&-3\end{pmatrix},\quad U=2,\quad
 V=\begin{pmatrix}16&11\\-3&1\end{pmatrix}.
$$
Now $7D=(4u+v)^2$ and
$$
       m=(4u+v)/7,\quad D=7m^2,\qquad
                  r=q-\frac{2(-1)^{|B|}}{7m^2}.                \tag{4}
$$
In both cases $D=2/|r-q|$. The reduced denominator lies between
$1/(n|r-q|)$ and $D$ since distinct rationals of denominators
$n,N$ differ by at least $1/(nN)$.

## Using a common difference

Take any finite list of blocks with the same $\Delta$. A code
chooses blocks and digits $s\in\{1,2\}$ independently. Its
right-hand value $X_\alpha$ reads $P_1 s_1 P_2 s_2\cdots$ and
$Z_\alpha$ reads $P_1^* s_1 P_2^* s_2\cdots$. Then
$$
                        X_\alpha-Z_\alpha=\Delta .
$$
Indeed start at $(b/D,c/D)$ for one block, append the finite
substitution pairs from right to left using (1), and take limits.
At the marked 3 use the right arm for code $\alpha$ and the left
arm with value $1-Z_\beta$, where the latter replaces its very
first $Z$ by $B$. Thus the actual bilateral reading is
$$
  \ldots P^\beta_3 s^\beta_2 P^\beta_2 s^\beta_1 T^\beta_1
          \ 3\ P^\alpha_1 s^\alpha_1 P^\alpha_2 s^\alpha_2\ldots .
$$
Put $K=\{X_\alpha\}$. The marked heights are precisely $r+K-K$.
The diagonal choices all give $r$. The
[noncentral and exit checks](guards.md) below are essential for
passing from this formula to actual spectra.

If the $P$ words are prefix-free and there are $N$ of them, the
$2N$ maps $F_{P s}$ have disjoint images of $J$ and absolute
derivative at least $(4D)^{-2}$ since the denominator is $c+D(s+x)$,
with $c\le D$, $s\le2$ and $x\le1$. Thus
$$
               \dim_H K\ \ge\
                        \frac{\log(2N)}{2\log(4D)} .             \tag{5}
$$
For this bound put equal probabilities on the maps and stop at
the first cylinder below a chosen length. Its probability is
at most a constant times length to the indicated exponent by
the minimum derivative. For this fixed list the stopped intervals
are disjoint, with bounded overshoot and distortion, giving the
ball mass bound. The conclusion holds also for either projection
of the exact diagonal pairs since the sum is constant.
