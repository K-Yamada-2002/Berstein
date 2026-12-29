# Twisted estimates at and away from the origin

Fix $A\ge4$, $A\le t\le A+1$, and write $s=d(t)$.
Use the [blocking proof](../2026-12-28-periods/README.md),
in particular its factorial family $\mathcal V(t)$ of open words,
$\ell_w=Q_w^{-2}$ and $\mu_b(w)=1_{\mathcal V_b(t)}\ell_w^s$.
Here $Q_w$ is the continuant. Constants can depend on $A$.
Use $\rho_w=F_{w^{\rm rev}}(0)$ and $x_w=F_w(0)$.
Set $\tau(w)=-\log\ell_w$.

Let $F$ be any joint test of the first $m$ and reversed last $m$
digits with $|F|\le1$. For $n\ge2m$ define
$$
        Z_{n,m}(z;F)=\sum_{w\in\mathcal V_n(t)}
                     e^{-(s+z)\tau(w)} F(w).
$$
At every fixed $\epsilon>0$ there are $c>0,C<\infty$ such that
$$
       |Z_{n,m}(i\xi;F)|\le
                  C(1+|\xi|)^C e^{-c(n-2m)}
                     \qquad(|\xi|\ge\epsilon).                  \tag{1}
$$
We also have (1) for the periodic sum on words $H(w)\le t$,
with $\tau$ replaced by the logarithmic derivative length
$\lambda(w)$ and a test on just the first $m$ digits, replacing
$n-2m$ by $n-m$. All bounds are uniform in $t$. The unperturbed
open and periodic bounds already cover bounded lengths.

## 1. A link on the imaginary axis

Use $L^2(\mu_b)$ with kernel products integrating the common
variable against $\mu_b$. Write
$$
 K_\xi(U,V)=1_{\mathcal V_{2b}(t)}(UV)
                (1+\rho_U x_V)^{-2(s+i\xi)},\qquad
 T_\xi=K_\xi\,\operatorname{diag}(e^{-i\xi\tau}).
$$
At $\xi=0$ abbreviate the kernel to $K$. We show
$$
       \|K_\xi\|\le C|\xi|^{-c_1}
   \quad (|\xi|\ge 2,\ b\ge B_0\log(2+|\xi|)).                 \tag{2}
$$

First remove the indicator. With $Y=|\xi|$ and $h=Y^{-1}$
each marginal of $\rho_U,x_V$ has mass at most $C h^{s}$ on
every interval of length $h$. Indeed stop at scale $h$,
using $2^{1-b}\le h$. Only boundedly many stops can meet the
interval, by disjoint cylinder interiors and comparable lengths.
Their extensions cost a bounded factor by factoriality and the
[uniform length sums](../2026-12-28-absolutely/words.md#2-uniform-pressure-for-the-larger-family).
For the claim on $\rho_U$ use reversal.

On Lebesgue space the kernel $(1+xy)^{-2(s+i\xi)}$, localized
by fixed smooth cutoffs equal to 1 on $[0,1]$ and supported
slightly beyond, has norm $O(Y^{-1/2})$. Indeed after composing
with its adjoint the derivative of the phase difference in $y$
is $-2\xi(x-x')/((1+xy)(1+x'y))$. Off $Y|x-x'|\le1$ integrate
by parts twice, giving a kernel bounded by
$C(1+Y|x-x'|)^{-2}$. Integration in either variable proves
the assertion. The same proof with the same order works for
$h^j\partial_x^{j_1}\partial_y^{j_2}$ of the localized kernel,
$j=j_1+j_2$, $0\le j_i\le1$, since the amplitudes left after
factoring out the phase have uniformly bounded derivatives.

To transfer to the discrete spaces, average the value of a
function at $x$ by writing it as the average of $f(x+v)$
for $0<v<h$ minus the integral of $(1-v/h) f'(x+v)$ there.
Use the formula in both variables on the localized kernel.
In the bilinear form each shifted test becomes a Lebesgue
density of the form
$$
    h^{-1}\int_{u-h<x<u} g(x)\,k((u-x)/h)\,d\mu(x),\qquad |k|\le1,
$$
where $g$ may also depend on the word over $x$ and $\mu$
denotes the corresponding word mass. Its $L^2$ norm is at most
$C h^{(s-1)/2}\|g\|_{L^2(\mu)}$ by Cauchy–Schwarz followed by
integration in $u$. The powers of $h$ from the derivative
terms are precisely the normalizations used above. Hence the
indicator-free norm is $O(Y^{1/2-s})$. We use here the uniform
strict inequality $s>11/20$.

Reinsert the indicator first with the test on the last $l$
digits of $U$ and the first $l$ of $V$ only. This costs at
most $A^{2l}$ in norm by restriction to rectangles. Its error
in Hilbert–Schmidt norm is $O(e^{-c_2 l})$, uniformly for
$b\ge l$. To see this, a first differing site within $l/2$
of the join has full-word minimum in
$(t,t+C2^{-l/2}]$ by the restricted test. For fixed digits
to one side of this site, a one-sided interval of that length
costs $O(2^{-s l/2})$ in product mass. Use the side reaching
across the join with at least $\lfloor l/2\rfloor$ available
digits. Split the two blocks into pieces there, stop as for
the marginal bound (allowing a fixed factor in the scale),
and apply the upper length sums on all unused pieces.
The product weights of the stopped pieces differ from their
joint weight by a bounded factor. At a site farther away, at
distance $p$ digits from the join, use its original block
test and $C2^{-p}$ instead. Sum the latter errors geometrically.
This is the two-block version of the
[one-failure estimate](../2026-12-28-periods/cuts.md#2-cost-of-one-failure).
Taking $l=\lfloor c_3\log Y\rfloor$ with small fixed $c_3>0$
now gives (2), adjusting constants for bounded $Y$.

## 2. Bounded nonzero frequencies

On every compact band $\epsilon\le|\xi|\le M$ we have
$\|T_\xi^j\|\le C e^{-c_4 j}$ for all $j\ge0$, once $b$ is
large enough for the band. Use $R(U),L(V)$ for the row and
column sums of $K$. Fix a small $\alpha>0$. We show
$$
   R(U),L(V)\ge\alpha\quad\Longrightarrow\quad
         |T_\xi^2(U,V)|\le (1-c_\alpha)K^2(U,V).                \tag{3}
$$
The [two-step construction](../2026-12-28-periods/matrix.md#2-a-two-step-lower-bound)
provides words $P,Q$ of uniformly bounded lengths such that
all middle blocks $X=P\,2\,Z\,2\,Q^{\rm rev}$ with $Z$
safe under arbitrary exteriors pass both link tests. Take
$Z$ to be two such safe words of prescribed lengths tending
to infinity, separated by
$$
          2^a\,W\,2^a,\qquad W=1\,2^k\,1\,2
                          \quad\text{or}\quad 1\,2^{k+1}\,1 .
$$
These insertions preserve safety since digits 1 and 2 always
pass for the full alphabet. For fixed $k,a$ each choice has
total real contribution bounded below independently of $b$,
by the positive lower mass of safe words at each large length.
Corresponding terms for the two choices have comparable weights.

For a fixed pair of safe words the two phases, up to a common
factor, are the powers $-2i\xi$ of
$$
          Q_X(1+\rho_U x_X)(1+\rho_X x_V).
$$
The ratios for the two insertions tend uniformly as $a\to\infty$
to $d_k/d_{k+1}$, where
$$
 \begin{gathered}
  M_i=\begin{pmatrix}0&1\\1&i\end{pmatrix},
  \quad v=(\sqrt2-1,1)^T,\quad \Lambda=1+\sqrt2,\\
  d_k=\frac{v^T M_1 M_2^k M_1 v}{\Lambda^{k+2}v^T v}
          =d_\infty+d_*(-\Lambda^{-2})^k,\qquad d_\infty,d_*>0 .
 \end{gathered}
$$
Indeed $\Lambda^{-a}M_2^a$ converges to the orthogonal
projection onto $v$. The outer row and column in the
continuant product are nonnegative, so the relative convergence
is uniform after normalizing their sums. The two link factors
also have ratios tending uniformly to 1 by the common end
digits. The positive second coefficient follows since $M_1 v$
is not parallel to $v$. Choose $k$ with
$0<2M|\log(d_k/d_{k+1})|<\pi/2$, then choose $a$ large.
The two phases stay uniformly separated on the band.
Pairing these terms and using the triangle inequality elsewhere
gives an absolute loss bounded below, proving (3) since
$K^2$ is bounded.

Here are details of the passage to powers to avoid any
assumption about a minimum row sum. Use the real power bounds
[(4)](../2026-12-28-periods/matrix.md#1-finite-power-bounds)
through $e^{c_0 b}$. In a path of $j$ two-link steps with at
least half good steps as in (3), absolute integration gives
$C(1-c_\alpha)^{j/2}$. Otherwise mark $\lfloor j/8\rfloor$
nonadjacent bad steps away from the ends, specifying which
of the two sums is below $\alpha$ at each. There are at most
$4^j$ choices. The free segments have bounded kernels and the
integral of $K^2$ on each marked step is $O(\alpha)$ by the
row or column restriction. This gives
$C_0^j\alpha^{\lfloor j/8\rfloor}$ including the choices,
with $C_0$ independent of $\alpha$. Fix $\alpha$ small.
For one sufficiently large **fixed** $j$ these bounds and
bounded total mass give $\|T_\xi^{2j}\|\le1/2$ uniformly for
large $b$. Iteration gives the claimed estimate for all powers.

## 3. Corrections and the full sum

Use [the cut expansion](../2026-12-28-periods/cuts.md) with
$\zeta=i\xi$ and with no additive observable. Its estimates
(9) and (12) remain valid with constants independent of
$\xi$ when $b\ge B\log(2+|\xi|)$ for sufficiently large $B$,
even with arbitrary block lengths $\ge b$. Indeed singleton
factors have modulus one, link moduli are unchanged, and in
the scale errors the only loss is a factor $1+|\xi|$
multiplying $O(2^{-b(|J|-2)})$ in $L_J$ and
$O(k2^{-b(k-1)})$ in the log error on a circle. Absorb it
by decreasing the exponential rates. The failure probabilities
are unchanged.

Write $D(z')$ for the ordinary block series of the
[open formula](../2026-12-28-periods/open.md), using $z'$ as
a formal variable distinct from the frequency parameter.
For $b$ the least integer at least $B\log(2+|\xi|)$ we have
$$
     D(z')=z' a+O(e^{-c_5 b}),\qquad
               a=\operatorname{diag}(e^{-i\xi\tau}),
                 \quad |z'|\le e^{c_6 b},
$$
for some small $c_6>0$, by the preceding estimates.
For large $|\xi|$, (2) implies $I-D(z')K_\xi$ has bounded
inverse on this disk, reducing $c_6$ so that
$e^{c_6 b}C|\xi|^{-c_1}<1/2$. To choose constants in order,
first fix a threshold $M$ so that $C M^{-c_1/2}<1/4$,
then take $B$ large enough also for Section 2 on $[\epsilon,M]$,
then reduce $c_6$. On this compact band the inverse of
$I-z'a K_\xi$ is uniformly bounded on a disk of radius
$>1$ by Section 2 and unitary conjugation, independent of
larger $b$. The same is true with $D(z')K_\xi$ by taking
$B$ large enough. As $b$ stays bounded on the band, reduce
$c_6$ again to use the indicated disk throughout.

Consequently the ordinary string operators in (13) there
satisfy $\|R_k\|\le C e^{-c_6 b(k-1)}$ by Cauchy integration.
Take two end blocks of lengths in $[m+b,m+2b)$ leaving
$k$ ordinary blocks. With a nonempty middle string use
the decomposition $\sum_{i+j<k}A_i R_{k-i-j}B_j$ of the
[two-end proof](../2026-12-28-periods/open.md#2-two-ends-of-arbitrarily-long-open-words).
The end operator bounds in Hilbert–Schmidt norm are
$C e^{-c b i},C e^{-c b j}$ by the same cut bounds.
The leftover one or two segments have absolute integrated
cost $O(e^{-c b k})$ for $k$ large. Thus even joint tests
cost at most $C e^{C b-c b k}$, proving (1). For the periodic
case use a single block in $[m+b,m+2b)$ in the
[distinguished-block formula](../2026-12-28-periods/cycles.md#2-a-distinguished-block).
The trace norm conversion costs at most $A^b$, absorbed by
$e^{C b}$. Errors in (12) have already been accounted for.
Lengths too short for the decompositions are covered by
the real bounds, since $n-2m$ or $n-m$ is then $O(b)$.
