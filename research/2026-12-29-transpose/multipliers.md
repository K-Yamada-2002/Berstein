# Many multipliers at each scale

Let $d(t)$ denote the dimension of the fractional one-sided
projection of the sublevel $X_t$. Let
$$
 d_N(t)=\dim_H\{x:\lambda(x)\le t,\ \lambda(Nx)\le t\}
$$
in the notation of the
[simultaneous problem](../2026-12-28-finite-return/README.md).

**Proposition.** Fix $t\in(4.082,4.52173)$ and $\nu>0$.
There is $\sigma>0$ such that for every sufficiently large $T$
there are $\gg T^{d(t)-\nu}$ different positive integers $m$ with
$$
      |m/T-1|\le T^{-\sigma},\qquad
      d_{m^4}(t)>(2d(t)-1)/4-\nu .                              \tag{1}
$$
All estimates can be uniform over compact subintervals for
fixed $\nu$. In fact, writing $D_v$ for the one-sided projection
of $X_v$, for some $v<t$ the same lower dimension bound holds
for
$$
                      D_v\cap(1/m^2+D_v).                      \tag{2}
$$
At $t=4.1$ the right side of (1) can in particular exceed $.075$,
since [the 13-factor graph B](../2026-12-23-short/README.md)
gives $d(4.1)>.650277769704$. This uses displacement of two
ordinary arms, without requiring an additional marked center at
a prescribed height.

## The transpose choice

Take the independent [even-length loop words](../2026-12-28-slices/marked.md#uniform-finite-background-choices)
of dimension $d_*>d(t)-\nu/2$ with $d_*>1/2$. One can take
a smaller tolerance in this choice. They include the all-2
loop. Concatenations of these letters, including sequences
padded by 2s at both ends, have all heights below $t$ by a
fixed margin. Indeed they follow the finite outer graph built
at a lower cap. We may use a finite list of such choices with
a fixed positive margin to treat a compact interval. The
underlying alphabet is contained in $\{1,2,3,4\}$.

Let $W$ consist of a long fixed run of all-2 letters, an
arbitrary word of these letters (allowing all the loops),
and the same fixed run. Put
$$
            P=W\,1112\,W^*,\qquad m=d_{W2}=c_W+2d_W.
$$
In (1)–(2) of [the fold](fold.md) use $q=4$, $n=1$, $p=0$,
$A=Z=W$, $U=1112$ and $H$ the identity. Only the ordinary
block is used. Here
$$
  [1112]=\begin{pmatrix}2&5\\3&8\end{pmatrix},\qquad
  [2111]=[1112]^{\mathsf T},\qquad
  D=2(c_W+2d_W)^2,\qquad \Delta=1/m^2 .
$$
The sign uses $|W|$ even. Use several such words with a common
$m$. In both readings, using $P$ or $P^*$ with separators 1 or
2, all continuations belong to $D_v$ for some $v<t$. To check
this, at any digit 3 or 4 use its enclosing $W$ or reversed
$W$ continued outside by constant 2s, which stays below $t$
by the fixed margin, also upon reflection. At least the full
fixed padding is unchanged in each direction. Its length can
be chosen to keep the cost of both exterior changes below half
the margin. All digits 1 and 2 have height at most $2+2(5/6)$.
The same checks work after prefixing by constant 2s. On four
digits use $J=[1/5,5/6]$ for the interval and separation tests.

## Counting

Use the [small-window proof](count.md#counting-on-small-windows)
for the one-vertex graph of loop letters with the fixed runs
as $L,E$, with $a=1,b=2,n=1$, and $H_0=1$. The argument
$F_E(1/2)$ is in the outgoing all-2 letter interval by taking
the run longer than one letter. The renewal proof there
uses arbitrary continued-fraction word labels. At any sufficiently
small $\sigma>0$ we get $\gg T^{2d_*-\sigma}$ prefix-free
choices with $|m/T-1|\le T^{-\sigma}$. The multiplicity bound
is $O(T^{d_*})$. Discarding thin classes as in that proof
leaves $\gg T^{d_*-\sigma}$ values of $m$ with
$\gg T^{2d_*-1}$ choices each. The ordinary block formula and
the equal-weight argument give (2) dimension at least
$$
                  \frac{(2d_*-1)\log T+O(1)}{4\log T+O(1)} .
$$
Take $\sigma<\nu/2$ and $T$ large. This proves the claim
for (2).

Finally $\lambda(x)$ and $\lambda(x-1/m^2)$ are both at most
$v$ on (2). The displacement matrix
$\left(\begin{smallmatrix}m^2&-1\\0&m^2\end{smallmatrix}\right)$
is primitive of determinant $m^4$. The unimodular equivalence
in the simultaneous problem proves (1). The argument uses
no conjecture on the set of continued-fraction denominators.
