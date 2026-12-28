# A quantitative obstruction at three alternating maxima

Let $u,v$ be bilateral digit words on $1,\ldots,m$ agreeing from
$i$ to $k$ inclusive. At a position $s$ write $L_s,R_s$ for the
changes in the two fractional arms when going from $u$ to $v$.
Write $h_s$ for the Perron height and $H$ for its supremum.

If $i<j<k$ and both $j-i$ and $k-j$ are odd, then
$$
 \max_{s\in\{i,j,k\}}\big(h_s(v)-h_s(u)\big)
 \ \ge\ (1-\rho)\max(|L_j|,|R_j|),
 \qquad \rho=(1+1/(m+1))^{-2}.
 \tag{1}
$$
The constant is independent of the two spacings. At each common
digit the change propagated across it reverses sign and is decreased
in absolute value by a factor at most $\rho$. Indeed this follows
by subtraction in $F_a(z)=1/(a+z)$, since both fractional values
are at least $1/(m+1)$.

To prove (1) suppose $|L_j|=D\ge |R_j|$. The case $D=0$ is
immediate. If $L_j<0$, the increase at $i$ is at least
$(1/\rho-\rho)D$. If $L_j>0$ and $R_j\ge-\rho D$, use $j$.
In the remaining case the increase at $k$ is greater than
$(1-\rho)D$. Reverse the words for the other ordering.

Thus if all three original heights are at least $t-\epsilon$,
a word in $X_t=\{H\le t\}$ agreeing on the segment has both arms
at $j$ within $\epsilon/(1-\rho)$ of the original ones. In
particular for three maxima at $t$ the whole cylinder in $X_t$
is a singleton, since the fractions determine the expansions.
For comparison the [three-height theorem](../2026-12-25-height-multiplicity/README.md)
gives periodicity already without the parity requirement. Here
we use the alternating signs to control **other** words and allow
errors in the three heights.

## A uniform threshold for a periodic word

Suppose $u$ has least period $n$, with $b=H(u)\in[4.1,4.312]$,
and its maximizing indices occur in both parities. Use
$$
 p=\begin{cases}n& n\text{ even},\\ 2n& n\text{ odd},\end{cases}
 \quad
 s=\begin{cases}2n& n\text{ even},\\ 3n& n\text{ odd},\end{cases}
 \quad
 T=\operatorname{tr}\prod_{\ell=0}^{p-1}
        \begin{pmatrix}u_\ell&1\\1&0\end{pmatrix}.
$$
For **any** bilateral word $v$ on positive digits agreeing on an
$s$-letter segment with $u$, either $v=u$ in the stipulated phase or
$$
                         H(v)\ge b+\frac{9}{2000\,T^2}.       \tag{2}
$$
This uses no period bound. In particular the two one-sided departure
minima are strictly greater than $b$. For odd $n$ the trace $T$
is the square of the trace of the primitive product plus two.

If $H(v)>4.35$ the claim holds immediately. Up to that cap both
words use at most 3, since even a 4 would give height at least
$4+2/5$. If agreement ends somewhere to the right, use the last
$s$ matching positions before that mismatch. For even $n$ the
last $n$ positions contain a pair $j<k$ of opposite-parity maxima.
Choose a maximum $i$ of parity opposite to $j$ in the preceding
$n$ positions. For odd $n$ take three occurrences of the same
maximizing phase at distance $n$ apart. In both cases there are
at most $p-1$ matching digits after $j$ before the mismatch.

All ternary fractional tails lie in $[.263,.792]$ and first-digit
images are separated by more than $1/20$. The continuant $q$ of
the common prefix to the right of $j$ is at most $T$, by completing
it to a full rotation of the $p$-letter word. The full continuant
is a diagonal entry and trace is invariant by cyclic permutation.
For empty prefix use $q=1$. On $[0,1]$ the derivative magnitude
of that common prefix map is at least $1/(4q^2)$. Apply (1) with
$1-\rho=9/25$ to get (2). For a left mismatch use reversal,
preserving the trace by transposition.

For a one-sided expansion with infinitely many matches of length
$s$ and with infinitely many subsequent departures, take a bilateral
limit at such right mismatches preceded by at least $s$ matches.
One can select these by using the first mismatch after each
occurrence. Its height supremum is at most the Lagrange constant,
by convergence of each fixed coefficient. For finite limsup the
digits are eventually bounded. Thus the same lower bound applies
unless the expansion is eventually the given periodic orbit.
