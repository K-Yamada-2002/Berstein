# Exact contacts with a common periodic end

Let $q=41/10$ or $43/10$ and put $p=10(q-3)$.
Use $F_d(x)=1/(d+x)$, $F_w$ in reading order, and $[w]$ for its
matrix (lower row $c_w,d_w$). We write $A x$ for the fractional
linear action of a matrix and use ordinary multiplication on
column vectors. Put $J=[1/4,4/5]$.

## The matrix calculation

Use
$$
 C=\begin{pmatrix}-10&p\\0&10\end{pmatrix},\quad
 M=\begin{pmatrix}-7&8\\9&4\end{pmatrix},\quad
 P=[12221]=\begin{pmatrix}12&17\\17&24\end{pmatrix},\quad
 Q=[21122]=\begin{pmatrix}5&12\\13&31\end{pmatrix}.
$$
Thus $C x=q-3-x$. In subscripts and strings also use $P,Q$ for
their digit words. We have
$$
 C^2=100\,\mathrm{Id},\qquad \det M=-100,\qquad PM=MQ.
$$
Here are two particular pairs $X_0,Y_0$ satisfying
$[X_0]M=C[Y_0]$.

| $q$ | $X_0$ | $Y_0$ |
|---|---|---|
| $41/10$ | `21221` | `12122` |
| $43/10$ | `112132221` | `12111111122` |

Start more generally with any pair $X,Y$ satisfying
$$
                         [X] M=C[Y].                         \tag{1}
$$
It follows that $X,Y$ have the same parity, $d_X\asymp d_Y$,
and one can append the pair $P,Q$ repeatedly while preserving (1).
Periodically continuing gives the exact central height $q$,
by passage to the limits. Indeed $M$ sends the attracting fixed
point of $Q$ to that of $P$, as follows also from the matrix
identity applied to the positive eigenvector of $Q$.

Instead append $P^m,Q^m$ and leave this periodic pattern.
The next words are `3` and `21`. Write
$$
 Z=[3],\qquad V=[21],\qquad
 MV=\begin{pmatrix}9&17\\17&21\end{pmatrix},\qquad
 H=10Z-MV=\begin{pmatrix}-9&-7\\-7&9\end{pmatrix}.
$$
This choice gives the identity
$$
                     P H Z^3=-H.                             \tag{2}
$$
Let $z=(\sqrt{13}-3)/2$, the fixed point of $Z$,
$\Lambda=18+5\sqrt{13}=(3+z)^3$, $\epsilon=\Lambda^{-2m}$.
Both $P$ and $Q$ have eigenvalues $\Lambda,-1/\Lambda$.
Their entries at power $m\ge1$ are comparable to $\Lambda^m$ by
diagonalization (positive left and right Perron eigenvectors).
Write $A=XP^m$, $B=YQ^m$. Evaluate the height at the two outgoing
words followed by all 3s. With $v=(MV)z$,
$$
 \begin{aligned}
 t_* &=3+F_A(Zz)+F_B(Vz)=q+F_A(z)-F_A(v),\\
 1/4&< z<1/3<3/4<v<4/5,\\
 |t_*-q|&\asymp d_X^{-2}\epsilon,\qquad
 \operatorname{sgn}(t_*-q)=-(-1)^{|X|+m}.                    \tag{3}
 \end{aligned}
$$
In particular one can choose the sign by parity.

For $D_w(x)=c_w x+d_w$ we have
$$
 \begin{aligned}
 10(D_{A3}(z)-D_{B21}(z))
   &=(c_X,d_X)P^m H(z,1)^{\mathsf T}\\
   &=(-1)^m \Lambda^{-m}(c_X,d_X)H(z,1)^{\mathsf T}.
 \end{aligned}
$$
The first line uses the **bottom row** of (1). The second uses
(2) and the eigenvalue of $Z^3$. Each denominator is comparable
to $d_X\Lambda^m$. Thus the two absolute derivatives at $z$
have ratio $1+O(\epsilon)$. They have opposite signs.

## Continuing by independent tails

Fix a sufficiently long common pad $T$ of 2s. Use the maps
$$
       f=F_{A3\,3^{3m}T},\qquad g=F_{B21\,3^{3m}T}.
$$
If $|t_*-q|\asymp R$, their absolute first derivatives on
$[0,1]$ are comparable to $R\epsilon$, and their second derivatives
are $O(R\epsilon)$. Moreover
$$
 \sup_{x\in[0,1]} |3+f(x)+g(x)-t_*|+
                          \sup|f'+g'|\ll R\epsilon^2.          \tag{4}
$$
Indeed $F_{3^{3m}}$ fixes $z$ and has derivative comparable to
$\epsilon$ throughout. Before this suffix the sum of the two
derivatives at $z$ is $O(R\epsilon)$ and the second derivatives
are $O(R)$. On arguments within $O(\epsilon)$ of $z$ the sum is
still $O(R\epsilon)$. Integrate for the value bound and use
the chain rule for the derivative bound. All constants can
depend on the fixed pad. In particular the near cancellation
holds on the **whole common tail interval**.

## Guaranteeing a high center

In the [construction](pasts.md) we obtain (1) so that
$X\overline{P},Y\overline Q$ form an actual marked pair at $q$.
At all its other positions the heights are bounded by the lower
paired endpoint $A_q<q$ of the
[complete computation](../2026-12-28-double-430/mixed.md).
For $m$ large, changing both tails after $P^m,Q^m$ perturbs the
heights at positions in $X,Y$ by at most $2\cdot 2^{1-5m}$,
by the continuant contraction. The [integer tests](contact.py)
verify $A_q+10^{-6}<q-1/50000$. All digits of $P,Q$ are 1 or 2
and have heights below 4. For both new runs of 3s the last two
preceding digits are `21`. At their first 3 the inward tail is
at most $\max F_{12}(J)=14/19$ and the outward tail at most
$\max F_3(J)=4/13$. Thus the height is at most $999/247<4.05$.
The remaining 3s in the run have height below 4 since both
neighbors are at least 2. All 2s in the pad have height below 4.

For one explicit choice take the
[nine-word graph](../2026-12-23-short/README.md) after 32 twos,
starting from its all-2 vertex. Call its fractional tail set $K$.
It is strongly connected, with self-loops on 1 and 2 and
$s_K=\dim_H K>0.649110741755$. Preceding a path by all 2s gives
a legal bilateral word of height at most $(609-31\sqrt{26})/110
<4.0994$. Using just the pad costs at most $2^{-31}$. Thus all
noncentral positions are below $q-1/50000$. The same estimate
holds after any legal continuation of each path back to the all-2
vertex and then constant 2s.

More generally, for any $s<d(q)$ with $s>1/2$ take a
[finite independent block set](../2026-12-28-slices/marked.md#uniform-finite-background-choices)
$K$ of dimension greater than $s$ obtained from a principal
component strictly below $q$. This uses continuity of $d$ to
first choose a level $v<q$ with $d(v)>s$, then a finite outer
graph with a ceiling still strictly below $q$ and a loop family
of dimension greater than $s$. Use ternary graphs here, by the
mixed-digit bound in that construction. Choose a long enough
pad so that the distance to the actual past costs less than
half the ceiling margin. A finite prefix at block boundaries can
always be followed by constant 2s. In this case the uniform
noncentral bound is $q-c_K$ for some $c_K>0$.

For either choice, **every** element of $3+f(K)+g(K)$ is close
to $q$ when $R$ is small, since the unrestricted widths are
$O(R\epsilon)$. It is a strict maximum, belongs to $M_3$ and is
in $L_3$ by concatenating longer and longer marked blocks with
the indicated exits and diverging runs of 2s. At every fixed
radius, sufficiently late noncentral windows come from one
exited word off its center or from all 2s. The heights converge
uniformly with the window radius. The same exits put the heights
in the [support of variation](../2026-12-28-components/refinement.md#results)
of $d$ via finite words with both ends eventually all 2.
