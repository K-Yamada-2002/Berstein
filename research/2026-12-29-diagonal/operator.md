# Renewal for two arguments with one common word

## Graphs and measures

Let a finite primitive graph have edges labelled by nonempty
continued-fraction words on $\{1,\ldots,b\}$ with $b\ge2$. At each
vertex require distinct, prefix-free outgoing labels. Assume some
vertex branches. We use at vertex $i$ the compact set $K_i$ of
fractional tails from that vertex. Write $F_a(x)=1/(a+x)$ and compose
in reading order. For a path $U$ use also $F_U$ for the map of its
digit word. The bottom row is $(c_U,d_U)$ and
$\ell_U=d_U^{-2}$. Use $J=[1/(b+1),(b+1)/(b+2)]$. All one-digit
maps are strict contractions with invariant $J$ and pairwise
disjoint images. We can enlarge $J$ slightly while keeping these
properties. For $x,y\in J$ put
$$
 k_U(x,y)=\sqrt{|F_U'(x)F_U'(y)|},\quad
 t_U(x,y)=-\log k_U(x,y).
$$
Then
$$
 |F_U(x)-F_U(y)|=k_U(x,y)|x-y|,\qquad
 k_U(x,y)=\frac{\ell_U}{(1+r_U x)(1+r_U y)},\qquad r_U=c_U/d_U . \tag{1}
$$
In particular $k_U\asymp\ell_U$, uniformly, and $t_U$ has bounded
first and second derivatives. The increments per edge are uniformly
positive and bounded by compactness and finiteness.

Write $d=\dim_H K_i$. Here $0<d<1$. Recall the path argument in
[the pressure estimates](../2026-12-28-double/loss.md#pressure-and-finite-multiplicity).
For $p\ge0$ let $Z_n(p)$ be the sum of $\ell_U^p$ over paths of
$n$ edges. One has $Z_n Z_m\gg Z_{n+m}\gg Z_n Z_m$ since
$\ell_A\ell_B/4\le\ell_{AB}\le\ell_A\ell_B$, and fixed-length
connectors work by primitivity. For the lower comparison remove
a fixed connector length from $m$ first, using the upper inequality.
This also gives comparability to $Z_n$ when prescribing either
or both end vertices for all sufficiently large $n$. Thus
$Z_n(p)\asymp\exp(nP(p))$ for the log growth rate $P$. Uniform
exponential contraction with a bounded distortion constant and the
lower derivative bound make $P$ strictly decreasing and continuous.
$P(0)>0$ by branching. At every vertex there is a positive fraction
of uncovered length in $J$ after two steps, uniformly also in each
prefix by bounded distortion, so $P(1)<0$.
The zero is $d$ by cylinder covering and a probability with
cylinder weights comparable to $\ell_U^d$. Obtain that probability
as a subsequential limit of normalized weights on fixed-length
paths. At first crossing of a scale the intervals are disjoint with
comparable sizes, giving the ball bound.

Use disjoint copies of $J$ at different vertices, with the same local
coordinate. Put $I_{i,e}=F_e(J)$ on copy $i$ for an edge $e:i\to j$.
On that interval the expanding map $T$ applies $F_e^{-1}$, going
to copy $j$. Denote by $I$ the union of these closed intervals.
For $s\in\mathbb C$ let
$$
 (\mathcal L_s h)_j(x)
   =\sum_{e:i\to j} |F_e'(x)|^s h_i(F_e(x)),
 \qquad x\in I\text{ on copy }j.
$$
It acts on functions $C^1$ separately on the finitely many intervals.
At $s=d$ take a positive eigenfunction $H$ and a positive dual
eigenmeasure $m$ at eigenvalue 1, with $m(1)=m(H)=1$.
Write $m_i$ for the restrictions, not separately normalized. Then
$$
 m_i(F_U E)=\int_E |F_U'|^d\,dm_j\qquad (U:i\to j,\ E\subset K_j).
$$
Here and below sets under measures are Borel. Thus $m_i$ is Ahlfors
$d$-regular, meaning $m_i(B(x,R))\asymp R^d$ at every $x\in K_i$,
$0<R\le1$, by stopping again.

## The one-argument strip

We give details to specify the only external spectral estimate.
The expanding map is piecewise analytic. Each branch maps its
entire interval onto the copy $J$ containing exactly the next
allowed intervals. Its edge shift is mixing. Use $\tau=\log|T'|>0$.
This is the setting of Naud,
[Expanding maps on Cantor sets and analytic continuation of zeta functions, Definition 2.1 and Theorem 2.3](https://www.numdam.org/article/ASENS_2005_4_38_1_116_0.pdf#page=6).
To check non-local integrability choose two loops $A,B$ based
at the branching vertex with distinct first edges. Repeating
$AB$ or $BA$ into the past gives different limiting reversed
fractions $r,r'$ because the two words have equal digit lengths,
are distinct and give distinct infinite periodic sequences. The
difference of the roof sums on one past word at $x,y$ is
$2\log((1+r_U x)/(1+r_U y))$. The derivative in $x$ of the
difference for the two infinite pasts is therefore
$$
                         \frac{2(r-r')}{(1+rx)(1+r'x)}\ne0 .
$$
Both past branches can precede any common outgoing interval there,
and the check holds at survivor points. By that theorem, for
$|\Im s|$ sufficiently large and $d-\eta<\Re s\le d$ one has
$\|\mathcal L_s^n\|_{C^1}\le C|\Im s|^2\theta^n$ for $n\ge1$
and some $\eta>0,\theta<1$.

Here is the rest of the strip argument, following the
[reviewed one-coordinate calculation](../../theory/verified/short-window-410.md#2-high-frequency-transfer-and-a-uniform-short-logarithmic-counting-window).
At $\Re s=d$ the iterates are bounded on $C^0$ by the path sums,
and the derivative is bounded by
$C(1+|s|)\|h\|_\infty+C\theta_0^n\|h'\|_\infty$ for some $\theta_0<1$.
At $s=d$ the Cesàro averages on 1 have positive upper and lower
bounds and uniformly bounded second derivatives by (1), so a
$C^1$ subsequential limit gives $H$. Normalize by $H$ to a
Markov operator on the survivors. A weak limit of dual Cesàro
averages from a point gives a stationary law, and division by
$H$ and normalization give $m$. All cylinders have positive mass
by connectivity, branch positivity and disjointness.

The essential spectral radius on $C^1$ is less than 1 by the
derivative estimate. Indeed approximate the input separately by
finite-rank Bernstein operators with uniformly bounded derivative
norm and sup error tending uniformly to zero on the $C^1$ unit
ball. The estimate persists in a smaller strip, allowing the
additional factor $e^{C|\Re s-d|n}$. Unit-modulus eigenfunctions
on the line $\Re s=d$ cannot vanish identically on the survivors,
since inverse branches converge uniformly in distance to them.
After normalizing by $H$, equality in the triangle inequality at
a maximum on the survivors propagates to the dense backward orbit,
giving constant modulus and phase agreement on every branch.
At $s=d$ the mixing period gives only the eigenvalue 1 and constant
normalized restriction. Power boundedness excludes a Jordan block.
At $s=d+it$ with $t\ne0$, taking high integer powers of the
normalized eigenfunction on the survivors would contradict the
large-frequency bound at the multiples of $t$. For this use the
$C^1$ extension obtained by taking that power of the normalized
function on all intervals, then multiplying by $H$.

Consequently $(1-\mathcal L_s)^{-1}$ has a single simple pole
in a smaller strip about $d$, of residue $H m/\chi$ with
$\chi=\int \tau H\,dm>0$, by differentiation of the simple
eigenvalue. For bounded imaginary parts this uses analyticity
and compactness after the spectral exclusions. On the left the
large-frequency bound sums directly. To the right, putting
$B=1+|\Im s|$ and $u=\Re s-d$, one has an elementary bound
$CB/u$ for $u>0$ small by the positive roof minimum. For
$0<u<B^{-4}$ use the resolvent at $d+i\Im s$, of norm $O(B^2)$,
and the one-step perturbation norm $O(Bu)$ instead. This gives
a polynomial bound on the strip outside a neighborhood of the pole.

## The two-argument operator

Now use $C^1$ functions on the disjoint union of rectangles
$I_{j,e}\times I_{j,f}$ with **the same vertex** on the two sides.
Edges $e,f$ may differ. Define
$$
 (\mathcal A_s h)_j(x,y)=
  \sum_{a:i\to j} k_a(x,y)^s h_i(F_a(x),F_a(y)).
$$
Restriction $D$ to the diagonal satisfies $D\mathcal A_s=\mathcal L_s D$,
and $E h(x,y)=h(x)$ is a bounded right inverse of $D$.
On $\ker D$ we have on the same strip, shrinking it if necessary,
$$
         \|\mathcal A_s^n|_{\ker D}\|_{C^1}
                      \le C(1+|s|)\theta_1^n,\qquad\theta_1<1.
$$
Indeed after any nonempty common prefix, the two images belong
to the **same interval**, at distance $O(\theta_0^n)$. The
function vanishing on the diagonal gains this factor in value,
and each differentiated argument gains it by contraction. When
differentiating the weights use (1), summing absolute weights at
cost $O(e^{C|\Re s-d|n})$.

In the decomposition $E C^1\oplus\ker D$, the operator is block
triangular. Thus $(1-\mathcal A_s)^{-1}$ has the same pole and
polynomial control. Its residue is
$$
                   H_2\,(m\circ D)/\chi,\qquad D H_2=H .
$$
Here $H_2$ is positive and bounded away from zero. In fact
$\mathcal A_d^n EH$ converges to it by summing the geometric
decay on $\mathcal A_d EH-EH\in\ker D$. All terms before taking
the limit are uniformly positive by (1) and the path sums.

For a smooth test $\Phi(x,y,v)$ supported in a fixed compact range
of the last variable this proves
$$
 \begin{aligned}
 &\sum_{U:i\to j} k_U(x,y)^d
     \Phi_i(F_U(x),F_U(y),t_U(x,y)-L)\\
 &\qquad=\frac{H_{2,j}(x,y)}{\chi}
        \int_{K_i}\int_{\mathbb R}\Phi_i(z,z,v)\,dv\,dm_i(z)
          + O(e^{-\eta' L}\|\Phi\|_{1,N}).                     \tag{2}
 \end{aligned}
$$
Here the initial vertex $i$ is fixed by putting the test equal to
zero on all other copies. The norm takes up to one spatial
derivative and up to $N$ time derivatives, including mixed and
lower orders. To see (2), use the transform
$\widehat\Phi(w)=\int e^{wv}\Phi(\cdot,\cdot,v)\,dv$.
Invert on $\Re w>0$ small, summing the absolutely convergent
series to get $e^{wL}(1-\mathcal A_{d+w})^{-1}\widehat\Phi(w)$
in the inversion integral. Shift to $\Re w=-\eta'$ within the
strip. Integration by parts gives a factor $(1+|\Im w|)^{-N}$,
so a fixed sufficiently large $N$ handles the vertical integral
and makes horizontal boundaries tend to zero. All estimates hold
uniformly in the two arguments, including points in different
outgoing intervals.
