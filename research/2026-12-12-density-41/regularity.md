# Uniform smoothing for the binary continued-fraction set

This proves (3) and (4) of the [density argument](README.md).
The scale decomposition and averaging of frequency pieces are inspired by
[Algom, Rodriguez Hertz and Wang, *Absolutely Continuous Convolutions and Projections of Fractal Measures*, §§2–5](https://arxiv.org/abs/2609.36035).
Absolute continuity for each fixed pair alone would not justify (4).
We give the argument here for a separated Möbius system with a measure
of Frostman exponent above $1/2$.

## A. Renewal with varying tests

We use [Algom, Rodriguez Hertz and Wang, *Polynomial Fourier decay and a cocycle version of Dolgopyat's method*, (9), (10), Theorems 2.8 and 3.1](https://arxiv.org/pdf/2306.01275#page=33).
The two systems used below are the four matched maps on $I$ and
the sixteen binary maps $F_w$ of length four on $J$. Both are increasing
and extend smoothly to neighborhoods. For either system call its maps
$f_i$, let $p_i>0$ sum to one, and put

$$
 \rho=\max_i\sup f_i',\qquad B=\max_i\sup |(\log f_i')'|.
$$

[verify.py](verify.py) checks that $\rho<1/2$, all images are strictly
interior and pairwise disjoint, and there are two disjoint pairs with
$\inf |(\log f_i'-\log f_j')'|>4B\rho$ for each pair.
Thus for any index there is a pair avoiding it with the three images
disjoint. These are (9) and (10), with the paper's distortion constant
$2B$. Affine normalization to the unit interval multiplies both
logarithmic derivative gradients and $B$ by the original length.
The pair test uses the numerator $2|c_i d_j-c_j d_i|$ divided by an
upper bound on $|(c_i x+d_i)(c_j x+d_j)|$ for the two bottom rows.

Write $\sigma_w(x)=-\log f_w'(x)$ and $\pi$ for the stationary
probability. The following form allows a spatial argument in the test,
with a norm that includes the spatial derivative. For smooth $G(y,u)$
supported in a fixed compact $u$-window,

$$
 \sum_w p_w G(f_w(x),\sigma_w(x)-t)
 =\chi^{-1}\iint G(y,u)\,du\,d\pi(y)
  +O(e^{-\kappa t}\|G\|_{C^k}),\qquad t>0,
 \tag{6}
$$

uniformly in $x$, where $\chi=\int\sum_i p_i\sigma_i\,d\pi>0$.
The finite integer $k$ may be enlarged throughout.

For clarity, apply the cited resolvent theorem to
$P_s v(x)=\sum_i p_i\exp(-s\sigma_i(x))v(f_i x)$.
In a strip about the imaginary axis $(1-P_s)^{-1}$ has pole part
$v\mapsto(\int v\,d\pi)/(\chi s)$ and analytic remainder of at most
polynomial growth in the $C^1$ operator norm. This uses the negative
of the paper's transfer parameter. Put
$\widetilde G(y,s)=\int \exp(su)G(y,u)\,du$.
On a vertical line with small positive real part, integrate
$\exp(st)(1-P_s)^{-1}\widetilde G(\cdot,s)$ against $ds/(2\pi i)$.
Inversion and the geometric series give the left side of (6).
Indeed $\sigma_w$ grows at least linearly in length and the product
weights are unchanged by reversal of the summation order. On any
smaller closed strip, $N$ integrations by parts bound the transform
in spatial $C^1$ by $O((1+|\Im s|)^{-N}\|G\|_{C^{N+1}})$.
Take $N$ greater than the polynomial growth degree plus two. Shifting
to $\Re s=-\kappa<0$ inside that strip gives (6) by the residue.
Taking $G$ independent of $y$ gives (3).

## B. Binary measure and stopping words

For each two-digit word $v$ let $m_v=\inf_J F_v'$. The exact sum
$\sum_v\sqrt{m_v}=6476/6435>1$ allows a fixed $s>1/2$ with
$\sum_v m_v^s>1$. Use pair weights proportional to $m_v^s$ and take
products for four-digit symbols. Let $\mu$ be the resulting stationary
measure on $C$. Below all words are over these sixteen symbols.

Write $\ell_w=\sup_J f_w'$. Uniformly over words,
$\inf f_w'\asymp\ell_w$ and $\sup |f_w''|\ll\ell_w$, because
$|(\log f_w')'|\le B/(1-\rho)$. In particular
$\ell_{uv}\asymp\ell_u\ell_v$. Stop at the first prefix with
$\ell_w\le h$. These words partition the infinite codes and
$\ell_w\asymp h$ by the positive minimum one-step derivative and
bounded distortion. Their disjoint intervals have lengths comparable
to $h$. Each has mass $p_w\le(\inf f_w')^s$ by the chain rule.
Consequently $\mu([x-h,x+h])\ll h^s$, since only boundedly many
stopped intervals can meet it.

For any uniformly bi-Lipschitz image $\omega$ of this measure,

$$
 \int_{-R}^R|\widehat\omega(\xi)|^2\,d\xi\ll R^{1-s}
 \quad(R\ge1).
 \tag{7}
$$

Majorize the frequency cutoff by a constant times a Gaussian of width
$R$. Fourier inversion gives a bound by a constant times
$R\iint\exp(-cR^2|x-y|^2)\,d\omega(x)d\omega(y)$, which has the
stated order by the ball bound and dyadic shells.

## C. Uniform decay in the integral norm

Take $g,j$ as in (4) and $\nu=g_*\mu*j_*\mu$. For a Schwartz function
$K$ with Fourier transform supported in $1/2\le|\xi|\le2$, put
$K_R(x)=R K(Rx)$. We prove $\|\nu*K_R\|_1\ll R^{-\gamma}$ for some
$\gamma>0$, uniformly over the coordinate maps with the stated bounds.

Let $T=R^\epsilon$, $h=T/R$, $\Delta=T^{-2}$ for a sufficiently small
fixed $\epsilon\in(0,1/3)$. Stop both independent codes at scale $h$
as in B. For each stopped pair $(w,v)$ write $w=ub$ by peeling off
symbols from the **right** until $\ell_b\le\Delta$ for the first time.
This is possible for large $R$ since $h\ll\Delta$. We have
$\ell_b\asymp\Delta$ and $\ell_u\asymp h/\Delta$. All possible such
suffixes have total weight at most one because their reversals are
prefix-free under the same product probabilities.

Translate each pair separately and divide lengths by $h$.
The integral norm of its convolution with $K_R$ becomes that at
frequency $T$ in the normalized coordinates. For fixed $x_0\in J$,
put $x_b=f_b(x_0)$ and define

$$
 A_b(x)=(f_b(x)-x_b)/\Delta,\qquad
 B_v(z)=(j f_v(z)-j f_v(x_0))/h.
$$

Both are uniformly bounded and uniformly bi-Lipschitz. Here $j f_v$
means composition. Define $t=\log(\Delta/h)$,
$l_u=\sigma_u(x_b)-t$, $y_u=f_u(x_b)$. The first normalized summand is

$$
 \frac{g f_u(f_b(x))-g f_u(x_b)}{h}
       = g'(y_u)\exp(-l_u) A_b(x)+O(\Delta).
$$

Indeed $\|(g f_u)''\|_\infty\ll\ell_u$ and
$\ell_u\Delta^2/h\ll\Delta$. Replacing the summand by this approximation
costs $O(T\Delta)$ in integral norm by $\|K_T'\|_1=T\|K'\|_1$.
All $l_u$ for the stopped pairs are in a fixed bounded interval.

Let $\alpha=(A_b)_*\mu$, $\omega=(B_v)_*\mu$, and use a fixed smooth
nonnegative cutoff $\psi$ equal to one on that interval. Consider

$$
 G(y,l)=\psi(l)\int_{T/2\le|\xi|\le2T}
 |\widehat\alpha(g'(y)\exp(-l)\xi)|^2
 |\widehat\omega(\xi)|^2\,d\xi .
 \tag{8}
$$

For (6) it suffices to use one spatial derivative and $N$ derivatives
in $l$ as seen in its proof. In these norms (8) is $O(T^{N+2})$,
since the measures have bounded support and each differentiation
costs at most one power of $T$. Thus only $C^2$ control of $g$ is
needed. The main term of (6) is $O(T^{1-2s})$. Indeed, for each
$\xi$ integrate first in $l$ and substitute $g'(y)\exp(-l)\xi$.
Its absolute derivative is comparable to $T$ on the support. By (7)
this gives $O(T^{-s})$ for the first factor, and the second integrates
to $O(T^{1-s})$.

By Plancherel the squared $L^2$ norm of each approximate smoothed
pair is bounded by a constant times $G(y_u,l_u)$. For fixed $b,v$,
enlarge the nonnegative sum over the allowed $u$ to all words.
Equation (6) bounds this sum with weights $p_u$ by

$$
 O(T^{1-2s}+R^{-\kappa(1-3\epsilon)}T^{N+2}).
$$

Choose $\epsilon$ so small that $\epsilon(N+2)<\kappa(1-3\epsilon)$.
The estimate is uniform in $b,v$. Summing with weights $p_b p_v$
preserves it. On a fixed bounded interval containing the normalized
supports with a unit margin, Cauchy–Schwarz in space and then in
the original probability weights bounds the average $L^1$ norm by
a constant times the square root of this estimate. Outside, Schwartz
decay gives $O(T^{-2})$ uniformly. Taking the triangle inequality
over pairs and adding $O(T\Delta)=O(T^{-1})$ proves the claimed decay.

## D. Passing to the density

Choose a smooth low frequency cutoff equal to one on $[-1,1]$ and
zero outside $[-2,2]$. Its successive dyadic differences (cutoff at
$R$ minus cutoff at $R/2$) have precisely the support restriction
above. Thus the low frequency piece and the dyadic convolutions sum
absolutely in $L^1$, and their distributional limit is $\nu$. This
proves existence of its density. A translation by $|z|\le a$ changes
a piece by at most $O(\min(R^{-\gamma},aR))$ in $L^1$, using the
derivative bound on the kernel for the second estimate. The low piece
costs $O(a)$. Split the dyadic sum at $R=a^{-1/2}$ and integrate against
the compactly supported mollifier, allowing a fixed factor in $a$.
This proves (4) with $\beta=\min(1,\gamma)/2$.
