# Smoothing with both derivatives prescribed

The fixed-scale laws below are atomic. We compare them to the **density**
of a continuous sum even after smoothing at a scale substantially
smaller than the lengths of the selected cylinders.

## Setting

Use one of the [block systems](../2026-12-28-slices/marked.md#uniform-finite-background-choices).
Each letter is a distinct continued-fraction word of the same positive
even digit length. There are at least two letters. Write $F_i$ for
its map on $[0,1]$, $F_a=F_{a_1}\cdots F_{a_n}$ (composition in reading
order), $I_a=F_a([0,1])$. Use positive Bernoulli weights $p_i$ with
$$
 p_i\le(\min F_i')^D,\qquad 1/2<D<1.
$$
Use the grouping in the
[renewal lemma](../2026-12-28-slices/renewal.md#renewal-input)
once and for all. The condition on the weights persists by the chain
rule. Denote the attractor by $K$, the Bernoulli law by $\mu$ and
the Lyapunov exponent per grouped letter by $\chi>0$. Put
$\sigma(a,z)=-\log F_a'(z)$. The cocycle has uniformly bounded
derivatives in $z$ of orders 1 and 2, by the bottom row formula
$F_a'(z)=F_a'(0)/(1+r_a z)^2$ with $0\le r_a\le1$. All one-letter increments are
between strictly positive constants.

We use (2) of the renewal lemma, in the form
$$
 \sum_a p_a\,\Phi(F_a z,\sigma(a,z)-k)
 =\frac1\chi\int\!\int\Phi(x,t)\,dt\,d\mu(x)
       +O(e^{-\eta k}\|\Phi\|_{1,q}).                           \tag{1}
$$
The sum includes the empty word. The second variable of $\Phi$ has
fixed compact support, and the norm takes up to one spatial and $q$
time derivatives, including mixed derivatives. The exponent $\eta>0$
and the sufficiently large integer $q$ are fixed. We may use signed
tests by subtracting a smooth positive majorant of controlled norm.
The external input is [Algom, Rodriguez Hertz and Wang, Claim 2.1 and
Theorem 3.1](https://arxiv.org/pdf/2306.01275v2#page=33). In using
the proof of their Proposition 3.2, bound the transformed test also
in spatial $C^1$ by integrating by parts in time. Its decay of order
$q$ beats the polynomial bound on the pole-subtracted resolvent,
giving (1) by moving the contour a fixed distance. We only need smooth
compact time cutoffs. The verification of nonconjugacy by reversed
periodic words is in the linked lemma.

Let $f,g$ be $C^2$ on $[0,1]$ with absolute first derivatives bounded
above and away from zero, and bounded second derivatives. Use uniform
bounds throughout. Arbitrary translations are harmless. Let $p$ be
the density of $f_*\mu*g_*\mu$, with the uniform $L^1$ translation
modulus $O(|u|^\gamma)$ from the
[unfiltered estimate](../2026-12-28-slices/renewal.md).
Fix $z\in K$. Choose two nonnegative smooth functions $\varphi,\phi$
of integral one supported in $[-1,1]$. Use
$\varphi_\epsilon(u)=\epsilon^{-1}\varphi(u/\epsilon)$ and likewise
for $\phi$.

## Statement

Put $h=e^{-L}$, $\epsilon=h^b$, $l=h\epsilon^2$. For $F=f,g$ put
$$
 \begin{split}
  m_F(w)&=\chi p_w\,\varphi_\epsilon
       \big(\sigma(w,z)-\log|F'(F_w z)|-L\big),\\
  \nu_F&=\sum_w m_F(w)\,\delta_{F(F_w z)} .
 \end{split}
$$
Thus every selected word has $|(F F_w)'(z)|\in[h e^{-\epsilon},
h e^\epsilon]$ and cylinder length comparable to $h$.

**Lemma.** For all sufficiently small fixed $b>0$ there is $\xi>0$
such that, as $h\downarrow0$,
$$
                 \|\phi_l*\nu_f*\nu_g-p\|_1\ll h^\xi.             \tag{2}
$$
The constants work for all $z$ and all $f,g$ with the given bounds.
Changing $l$ by a factor in a fixed compact subset of $(0,\infty)$
is allowed.

## Large spatial scales

By (1), for every bounded $C^1$ test $H$,
$$
 \left|\int H\,d(\nu_F-F_*\mu)\right|
       \ll h^\eta\epsilon^{-q-2}\|H\|_{C^1}.                    \tag{3}
$$
Indeed the extra spatial derivative may differentiate the argument
of the time cutoff once. In particular the masses are $1+o(1)$
for $b$ small. Choose $0<a<\min(1/2,\eta/4)$. For a smooth Fourier
cutoff about zero at frequency $h^{-a}$ the $L^1$ error comparing the
two convolutions after this cutoff is $O(h^{\eta-a}\epsilon^{-q-2})$.
Test against an arbitrary bounded function convolved with the
reflected kernel. Its $C^1$ norm costs $O(h^{-a})$ times the sup
norm. Use (3) in each coordinate. The extra kernel $\phi_l$ costs
nothing here. Cutting off $p$ at this frequency and smoothing by
$\phi_l$ costs $O(h^{a\gamma}+l^\gamma)$ by its translation modulus.

## A band estimate

Fix a Schwartz kernel $\psi$ with Fourier support in a compact annulus
away from zero. Write $\psi_B(t)=B\psi(Bt)$. We will show, with a
suitable $c>0$ independent of $b$,
$$
   \|\psi_B*\nu_f*\nu_g\|_1\ll h^{\xi_0},\qquad
     h^{-a}\le B\le h^{-1-c},\quad \xi_0>0.                     \tag{4}
$$
Use
$$
 B=e^{(2+\beta)k},\quad \rho=e^{-k},\quad T=B\rho^2=e^{\beta k},
 \qquad \lambda=h/\rho^2 .
$$
First choose $0<\beta<\min(1,\eta/(2(q+1)))$ and $0<c<\beta/2$.
Then $k$ is comparable to $L$, and $\lambda$ tends to zero by a
power of $h$ even at the top of the band range. We will further
restrict $c$ below.

### Finite residual words

A stop at $r$ means the first prefix with $|I_w|\le r$. Its
length in space is comparable to $r$, by bounded distortion and
the minimum derivative. Any family of all words with
$|I_w|\asymp r$ has bounded multiplicity along each infinite
word, since the contraction is uniform. In particular their
$p_w$ sum is bounded. The finite measure
$$
           \sum_{|I_w|\asymp\lambda}p_w\,\delta_{F_w z}
$$
has mass $O((u+\lambda)^D)$ on every interval of length $u$.
Indeed all cylinders counted there lie in the interval enlarged
by $O(\lambda)$. Use bounded multiplicity on codes and the ball
estimate for $\mu$, which follows by stopping at the ball radius
and $p_w\le |I_w|^D$. The same estimate holds in total variation
with arbitrary weights of modulus at most a constant times $p_w$,
and after a uniformly bi-Lipschitz change of coordinates.

On the second arm take the stop $j$ at $\rho^2$ and write the
full word as $j H'$. For fixed $j$ keep the law of
$$
                 (g(F_j F_{H'} z)-g(F_j z))/\rho^2 .
$$
Use weights $\epsilon\,m_g(jH')/p_j$. Only $|I_{H'}|\asymp\lambda$
can contribute. This measure, denoted by $Q_j$, satisfies the
finite ball estimate just proved. Outside the law there is a
factor $p_j/\epsilon$.

On the first arm use every factorization $v i s H$, with $i$ one
letter and $s$ a stop at $\rho$ starting after $vi$. If
$u=F_s F_H z$, split the weight by
$$
  W(i,u,t)=\vartheta(t+\sigma(i,u))-\vartheta(t),\qquad
           t=\sigma(v,F_i u)-k ,
$$
where $\vartheta$ increases smoothly from zero below 0 to one
above 1. This split is exact. For a selected full word the
increments telescope along its prefixes at their actual arguments.
Every nonzero term has $|I_v|\asymp\rho$, so there are enough
letters after $vi$ to reach the stop $s$, as $h\ll\rho^2$ with
vanishing ratio. For each fixed $v,i$ along this word the stop
is unique. Necessarily $|I_H|\asymp\lambda$. We can sum over
all such $H$ in a fixed sufficiently wide range and freely sum
over the other words using these cutoffs.

### Removing the dependence of the weights on the scale variable

Write $z_s=F_s z$, $y=F_v F_i z_s$, $t_0=\sigma(v,F_i z_s)-k$.
Replace $u$ by $z_s$ in $W$ and its time argument. In the filter
of $m_f$ use the argument
$$
        \sigma(isH,z)+ k+t_0-\log|f'(y)|-L .
$$
In particular $\sigma(isH,z)$ keeps the **whole** residual
dependence. By the cocycle identity and the derivative bounds the
two changed arguments are each in error by $O(\rho)$. The
total-variation cost in the product is $O(\rho\epsilon^{-3})$.
Indeed one filter costs $O(\epsilon^{-1})$ and its derivative
$O(\epsilon^{-2})$. The $v,H,H'$ each run through families of a
bounded ratio of lengths in space. The sums of $p_i,p_s,p_j$ over
each of the corresponding choices are one. These estimates also
apply on the enlarged supports after the replacement.

Put $Z_s(x)=(F_s x-z_s)/\rho$. Taylor expansion gives
$$
 f(F_v F_i F_s F_H z)= f(y)+\rho^2 A(y,t_0) Z_s(F_H z)+O(\rho^3),
 \qquad A(y,t)=f'(y)e^{-t} F_i'(z_s).
$$
Indeed $F_v'$ and $F_v''$ are $O(\rho)$ and $F_v'(F_i z_s)=
\rho e^{-t_0}$. After band convolution the error costs at most
$O(\epsilon^{-2} T\rho)$ in $L^1$ by the kernel derivative.
Discard the joint translation $f(y)+g(F_j z)$ when taking the
norm for given $v,i,s,j$, and rescale by $\rho^2$.

Use the Fourier convention with exponential $e^{2\pi i x\tau}$
for inversion. The first filter is
$$
 \int \widehat\varphi(\epsilon\tau)
       e^{2\pi i\tau(k+t_0-\log|f'(y)|-L)}
       e^{2\pi i\tau\sigma(isH,z)}\,d\tau .
$$
The first phase has modulus one and is independent of $H$.
The absolute integral of the multiplier costs $O(\epsilon^{-1})$.
For fixed $i,s,j,\tau$ define
$$
 P=\sum_{|I_H|\asymp\lambda}p_H
            e^{2\pi i\tau\sigma(isH,z)}\delta_{Z_s(F_H z)},\qquad
 N(a')=\|\psi_T*((a'\cdot)_*P*Q_j)\|_1 .
$$
The measure $P$ satisfies the finite ball estimate uniformly
in $\tau$ since $Z_s$ is uniformly bi-Lipschitz. In particular,
although the remaining $P$ is complex, it is independent of $v$.
By the triangle inequality it remains to bound
$$
        \sum_v p_v W(i,z_s,t_0)\,N(A(y,t_0))                  \tag{5}
$$
uniformly, with an outside factor $O(\epsilon^{-2})$ from the
two filters. This separation is why selecting a thin band of final
derivatives does not eliminate the average over the earlier scale.

### The average

$N$ is uniformly bounded and $O(T)$-Lipschitz by the kernel
derivative. Smooth it in its argument at width $T^{-2}$. The
error is $O(T^{-1})$ and the mixed norm in (1) of the resulting
test in (5) is $O(T^{2(q+1)})$. Apply (1) starting at $F_i z_s$.
Changing $t$ to $A(y,t)$ in its main term uses a Jacobian uniformly
bounded above and away from zero on the time support. Thus (5) is
$$
       O\left(T^{-1}+e^{-\eta k}T^{2(q+1)}
                   +\int_{-C}^C N(a')\,da'\right).
$$

For $\nu=P,Q_j$ the Gaussian estimate, valid by taking absolute
values on the spatial side, gives
$$
      \int_{-C'T}^{C'T}|\widehat\nu(v)|^2\,dv
        \ll T(1/T+\lambda)^D .
$$
Indeed use a Gaussian majorant of the frequency interval,
integrate its inverse transform against the two variation measures,
and sum the ball estimate on annuli of radii $2^j/T$.
The support before convolution is bounded uniformly, so outside
a large fixed interval the $L^1$ tails of the convolutions are
$O(T^{-2})$ by Schwartz decay. By Cauchy–Schwarz on that interval
and in $a'$, followed by Plancherel,
$$
 \begin{aligned}
 \left(\int_{-C}^C N(a')\,da'\right)^2
 &\ll T^{-2}+\int_{|v|\asymp T}|\widehat Q_j(v)|^2
                 \int_{-C}^C|\widehat P(a'v)|^2\,da'\,dv\\
 &\ll T^{-2}+T^{1-2D}(1+Bh)^{2D}.
 \end{aligned}
$$
Here $T\lambda=Bh$ exactly. This factor keeps track of the atomic
resolution. Choose $c$ even smaller if necessary so
$$
             cD<\frac{a\beta(D-1/2)}{2(2+\beta)}.
$$
Then $T^{1/2-D}(1+Bh)^D$ is bounded by a positive power of $h$.
So are $T^{-1}$, $e^{-\eta k}T^{2(q+1)}$, $\rho$ and $T\rho$.
Now choose $b>0$ small enough to absorb all losses up to
$\epsilon^{-3}$ here and $\epsilon^{-q-2}$ in (3), and take
$2b<c$. This proves (4).

## Summation

Use a smooth dyadic partition starting with the cutoff at $h^{-a}$.
There are $O(L)$ terms in (4). Convolution with $\phi_l$ preserves
these bounds. For $B>h^{-1-c}$ one has $lB>h^{2b-c}$.
The $L^1$ norm of the band kernel after convolution with $\phi_l$
is $O_m((lB)^{-m})$ for every fixed $m$. After rescaling to a fixed
frequency annulus, the multiplier and its first two derivatives have
this bound by rapid decay. This gives the norm estimate by inversion
and two integrations by parts. Since the masses are bounded, the
high-frequency tail is summable at a power rate. The low-frequency
comparison now proves (2).
