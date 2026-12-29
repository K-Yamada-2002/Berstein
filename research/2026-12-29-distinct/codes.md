# Reading the trace and its rational companion

All statements here concern ordinary continued fractions on a finite
alphabet of positive integers. Put
$$
   F_i(x)=1/(i+x),\qquad [i]=\begin{pmatrix}0&1\\1&i\end{pmatrix}.
$$
For a word $W$ take products in the order of reading, write $W^*$
for reversal, and write
$$
    [W]=\begin{pmatrix}a&b\\c&D\end{pmatrix},\qquad
    e=\det[W]=(-1)^{|W|},\qquad Q(W)=D,\qquad \ell_W=D^{-2}.
$$
Thus $[W^*]=[W]^{\mathsf T}$, $F_W(0)=b/D$, $F_{W^*}(0)=c/D$.
We use $\ell_U\ell_V/4\le\ell_{UV}\le\ell_U\ell_V$,
$\ell_U/4\le |F_U'|\le\ell_U$ on $[0,1]$ and
$\ell_U\le 2^{1-|U|}$.

## Two values at one mark

For a word $kW$ with one specified digit $k$ put
$$
 N=kD+b+c,\quad r=N/D,\quad m=\sqrt{N^2+4e}/D .               \tag{1}
$$
Here $N$ is the trace of the digit matrix of $kW$. The height at
the marked digit of the periodic word $\overline{kW}$ is $m$.
Indeed if $x=[0;\overline{Wk}]$, $y=[0;\overline{W^*k}]$, then
$$
     x=b/D+e/(D^2(k+c/D+x)),\qquad
     y=c/D+e/(D^2(k+b/D+y)).
$$
The two positive numbers $k+c/D+x,k+b/D+y$ are roots of the
same quadratic $z^2-rz-e/D^2=0$ and choose the larger root
for $D$ large by their lower bound 1. Thus $k+x+y=m$. We use
only $D$ large. Also $|m-r|=4/(D^2(m+r))\asymp D^{-2}$.

Assume the arithmetic conditions
$$
                 (D,b-c)=(D,b+c)=1.                           \tag{2}
$$
Then $r$ has reduced denominator $D$, and $m^2$ has reduced
denominator **exactly** $D^2$, since
$N^2+4e\equiv(b-c)^2\pmod D$. The height $m$ is irrational since
$N^2+4e$ is strictly between consecutive squares for $N$ large.
For each fixed $k$ only $D^{o(1)}$ words can have the same $m$,
and the same bound holds separately for $r$. Indeed each of
the two values recovers $D$, and then $N$ for a fixed choice
of $e$. Put $S_0=N-kD$. We have
$$
                  b^2-S_0 b-e\equiv0\pmod D .
$$
At every prime dividing $D$ the derivative at the solution is
$2b-S_0=b-c$, a unit. Thus each of at most two simple roots lifts
uniquely at each power, by expanding to first order. This includes
the prime 2. Chinese remaindering gives at most $2^{\omega(D)}$
possibilities, which is $O_\epsilon(D^\epsilon)$ for every
$\epsilon>0$ by separating the finitely many primes below
$2^{1/\epsilon}$. As $0<b<D$ here, $b/D$ determines a finite
continued fraction with at most two expansions. This counts words
even before cyclic identification. A unique maximizing position
in one displayed period already implies that the period is primitive.

## Block products for the maximum

Let a block alphabet consist of distinct digit words, of one
fixed positive even length, with at least two choices. Its
Bernoulli law gives a probability measure $\mu$ on the limit set
$K$. Require positive weights
$$
             p_i\le(\min_{[0,1]} |F_i'|)^s,\qquad s>1/2,       \tag{3}
$$
where here $i$ denotes a block. Also require all four blocks
$2^a ij 2^b$ for $i,j\in\{1,2\}$ and some fixed $a,b\ge0$.
For two fixed arms $A,B$, use the projection
$$
                   t=k+F_A(x)+F_B(y),\qquad x,y\in K.
$$
Take
$$
             W=A U J V^* B^*,                                  \tag{4}
$$
where $U,V$ are independently chosen strings of blocks,
and $J$ is a sufficiently long **fixed** string of 2s.
The position $k$ is required to be the **unique maximum**
in $\overline{kW}$ for all sufficiently long $U,V$.
Only this last property is required of a spectral application
of the counting result for periodic maxima.

One sufficient setup is as follows. The central part
$B^* k A$ with constant 2s on both sides has a single maximum
at $k$, higher by a fixed margin than at every other position.
The two outward words end with long pads of 2s. Infinite
concatenations of blocks, including extension by constant 2s
at block boundaries, have a global ceiling strictly below
the marked maximum. The pads in $A,B$ and $J$ are long enough
to keep the margins after any change beyond one pad. This
works by comparing finite windows through a pad: an error in
a tail after $n$ digits costs at most $2^{1-n}$. For the two
sides of $J$, compare to the exterior of all 2s on the
respective side. The reversal on one side preserves all
two-sided heights. A periodic maximum constructed this way
belongs to both spectra. It belongs also to the support of
variation of the arm dimension in the range below: truncate
at the centers of the pads $J$ in increasingly long repetitions
and continue with constant 2s. If necessary take $J$ longer
so near each new truncation the heights are strictly below
the maximum. The maxima of the padded words converge to the
periodic maximum. Use the
[principal component characterization](../2026-12-28-components/refinement.md#results).

## When the rational companion also works

We give sufficient conditions, which we do **not** impose in
the periodic count. Use $k=3$. Write $\bar B$ for a digit word
with $F_{\bar B}=1-F_B$. Replace initial `11` by `2`, `12` by
`3` or `2` by `11`, for instance. Require the resulting alphabet
to stay in the proposed range. Let there be two different choices
$d$ of a single digit such that each of the unmarked central
pieces
$$
                         (\bar B)^* d A
$$
with 2s outside has all heights below the reference maximum by
a fixed margin, retained when the pads are used. Let
$P=A U J V^*(\bar B)^*$. Since $[\bar B]$ has the same bottom
row as $[B]$,
$$
             [P]=\begin{pmatrix}b-a&b\\D-c&D\end{pmatrix},
                       \qquad r=4+\frac{b-(D-c)}D .
$$
For every infinite code $d_1 d_2\ldots$ of the two digits let
$X$ be the value of $P d_1 P d_2\cdots$ and $Z$ that of
$P^* d_1 P^* d_2\cdots$. By the
[transpose identity](../2026-12-28-traces/proof.md#2-the-exact-difference)
we have $X-Z=r-4$. Use the marked seam $B^*3A$ once and
the unmarked seams elsewhere with the independent codes in
the two directions. The outward arms are $X$ and $1-Z'$,
so the values are exactly $r+K_W-K_W$ with $K_W$ the set
of these $X$. Every such code has a unique maximum at the
mark by the same window comparisons. Truncation in the pads
and concatenation with increasing runs of 2s prove
$$
       r+K_W-K_W\subseteq L\cap M\cap S,\qquad
       \dim_H K_W\ge\frac{\log 2}{2\log((b_*+2)D)}
                                                               \tag{5}
$$
in the range of the principal component theorem, where $b_*$
bounds all digits. Indeed the maps $F_P F_d$ have separated
images on the bounded-digit interval, with absolute derivative
at least $((b_*+2)D)^{-2}$, so the uniform choice of digits
gives this dimension bound. The actual words use only the
specified alphabet, including for the limsup. The exact fiber
at $r$ contains a graph over $K_W$. Joining at the mark two
different such pairs using a common vertex would exceed $r$
for one of the two orders. Consequently the sublevel at $r$
cannot be presented by a finite labeled graph.
