# Smoothing after conditioning both tails

The binary special case and a review of the external renewal input
are in [the density-one proof](../../theory/verified/2026-12-27-density-one/README.md).
We give details for the subsystems and the norm required here.
The approach uses the scale averaging of
[Algom, Rodriguez Hertz and Wang](https://arxiv.org/abs/2609.36035).
Their qualitative absolute continuity conclusion alone would not give
the uniform estimates below.

## Statement

Use **one fixed** equal-length even block system from
[the background construction](marked.md). Write $\mathcal C$ for its
attractor and $\mu$ for its Bernoulli measure. Take $f,g$ on $[0,1]$
with absolute first derivatives between two fixed positive constants
and with uniformly bounded continuous second derivatives. The sign
on either side can be negative. For independent $x,y\sim\mu$ the law
of $f(x)+g(y)$ has a density $p$ satisfying, for some $0<\gamma<1$,
$$
            \|p(\cdot+z)-p\|_1\le C |z|^\gamma.             \tag{1}
$$
The constants may depend on the system and the derivative bounds,
with arbitrary translations allowed. In particular this applies
after fixing two block prefixes whose interval lengths are
comparable to $h$ and dividing output by $h$, with uniform constants.
Indeed $F_w'$ has bounded distortion and $|F_w''|\le2|F_w'|$
on this interval, by the bottom row formula. Conditioning leaves
independent copies of $\mu$.

A block of the system is now one letter. Conditional probabilities
of length-$n$ words are products $p_w$ of the letter probabilities.
Cylinder masses are at most the $D$ power of interval lengths by
the minimum derivative bound, with $D>1/2$. A stop at scale $h$
takes the first prefix with $|F_w([0,1])|\le h$. Its length is
at least $c h$, by bounded distortion and the fixed minimum child
length. Distinct stopped intervals have disjoint interiors by
continued fractions. Consequently $\mu(B(x,h))\le C h^D$.
The same estimate holds with a uniform constant for the images
under any of the above maps, including normalized cylinders.

## Renewal input

Apply [Claim 2.1](https://arxiv.org/pdf/2306.01275v2#page=6) and
[Theorem 3.1 and the proof of Proposition 3.2](https://arxiv.org/pdf/2306.01275v2#page=33)
of Algom, Rodriguez Hertz and Wang. The IFS is analytic,
orientation preserving, uniformly contracting on $[0,1]$, with
strictly positive probabilities. Here is a check of the
nonconjugacy hypothesis. If $H$ conjugated it to a linear IFS
in their sense, the second derivative of each conjugated iterate
would vanish on the conjugated attractor, by the chain rule.
For a generator $A$ and $u=(\log|H'|)'$ we would get, on
$\mathcal C$,
$$
 u(x)=u(A^n x)(A^n)'(x)+(\log (A^n)')'(x).
$$
The last term is $-2r_n/(1+r_n x)$ where $r_n$ is the previous
denominator divided by the last denominator of the iterated word.
It converges using the infinite periodic **reversed** word. Two
different blocks of equal length have distinct reversed periodic
fractions, whereas the first term tends to zero. This is impossible.
There are at least two blocks since $Z>1$.

After a fixed grouping of letters as in their Claim 2.1 the same
attractor, probability and Frostman estimates hold. Use these new
letters throughout the renewal calculation. Put
$\sigma(w,x)=-\log F_w'(x)$ and let $\chi>0$ be the mean one-letter
increment in stationarity. Choose an integer $q>2+\gamma_0$ for the resolvent growth exponent
$1+\gamma_0$ below. For nonnegative tests $\Phi(y,t)$
on a fixed compact range in the real variable $t$, use
$$
 \sum_{v} p_v\Phi(F_v(x),\sigma(v,x)-k)
  =\chi^{-1}\int \Phi(y,t)\,d\mu(y)\,dt
       +O(e^{-\eta k}\|\Phi\|_{1,q}),\quad k\to\infty.       \tag{2}
$$
The sum is over all words, including the empty word.
The norm includes continuous mixed derivatives up to one in
position and $q$ in time, including lower orders. To specify
the uniformity, in Theorem 3.1 the operator remaining after pole
subtraction is holomorphic in a strip, with ordinary $C^1$
operator norm $O((1+|\theta|)^{1+\gamma_0})$ for some finite $\gamma_0>0$.
The time transform of our test on a smaller strip has $C^1$
norm $O((1+|\theta|)^{-q}\|\Phi\|_{1,q})$ by integration by parts,
including for the position derivative. Their contour shift in the
proof of Proposition 3.2 therefore gives (2) uniformly in the
start and in these tests. For large $k$ the main integral is over
the full support. This uses a mixed norm even though the printed
error in that proposition lists time norms.

## Passing to an average of slopes

Take a fixed Schwartz kernel $\psi$ whose Fourier transform is
supported in a compact annulus and $\psi_R(x)=R\psi(Rx)$.
For the law $\lambda$ of $f(x)+g(y)$ we prove
$$
                    \|\psi_R*\lambda\|_1=O(R^{-\omega})       \tag{3}
$$
for some $\omega>0$. Write $R=e^{(2+\beta)k}$,
$\delta=e^{-k}$ and $T=R\delta^2=e^{\beta k}$. The small positive
constant $\beta$ will be fixed last.

Stop the second arm at $b$ of scale $\delta^2$. Fix $x_0$ and put
$Y_b=(g\circ F_b-g(F_b(x_0)))/\delta^2$. In the first arm take
every prefix $v$ followed by letter $i$ and a stop $s$ at scale
$\delta$ starting immediately after $vi$. Its argument after $vi$
is $u=F_s(x')$, $x'\sim\mu$. Put
$$
 W_{i,u}(t)=\vartheta(t+\sigma(i,u))-\vartheta(t),
       \qquad t=\sigma(v,F_i(u))-k,
$$
where $\vartheta$ increases smoothly from zero below 0 to one above
1. With weights $p_v p_i p_s$ multiply by $W_{i,u}(t)$. This gives
exactly the original law. Along each infinite code these nonnegative
weights telescope in the prefix length, since the true remaining
tail is used and $\sigma(vi,u)=\sigma(v,F_i(u))+\sigma(i,u)$.

Replace $u$ only in the weight and its time argument by $z=F_s(x_0)$.
The cost in total variation is $O(\delta)$. Indeed $\sigma(v,\cdot)$
has uniformly bounded derivative. The relevant $v$ have
$\sigma(v,F_i(z))-k$ in a fixed bounded interval. For fixed $i,z$
their probabilities sum to a bounded constant, by adding independent
letters on the outside from $F_i(z)$ and counting visits of the
increasing cocycle with uniformly positive increments. At each
length the word probabilities in this order are the same as in
the original order.

Set $y_0=F_v F_i(z)$, $t=\sigma(v,F_i(z))-k$ and
$Z_s=(F_s-z)/\delta$. On the support of the updated weight,
$$
 f(F_v F_i F_s(x'))=
 f(y_0)+\delta^2 A(y_0,t)Z_s(x')+O(\delta^3),
 \qquad A(y_0,t)=f'(y_0)e^{-t}F_i'(z).
$$
This is Taylor's formula with $F_v',F_v''=O(\delta)$ there.
After convolution the error costs $O(R\delta^3)$ in $L^1$.
Discard translations by the triangle inequality and then rescale.
For fixed $s,b,i$ the remaining bound is the renewal sum for
$W_{i,z}(t)N(A(y_0,t))$, starting at $F_i(z)$, with
$$
 N(a)=\left\|\psi_T*
           \big((a Z_s)_\#\mu*(Y_b)_\#\mu\big)\right\|_1 .
$$
This function is bounded and $O(T)$-Lipschitz by translating the
kernel. Smooth it in $a$ at width $T^{-2}$ with a nonnegative
mollifier. The uniform error is $O(T^{-1})$ and derivatives of
order $j\le q+1$ are $O(T^{2j})$. Hence the mixed norm in (2)
costs $O(T^{2(q+1)})$, using only two derivatives of $f$. In the main
term change $t$ to $A$, whose absolute derivative is $|A|$
bounded below on the time support. The bound for (3) is now
$$
 O\left(\delta+T\delta+T^{-1}+e^{-\eta k}T^{2(q+1)}+
                                  \int_{-C}^C N(a)\,da\right).
$$
All constants are uniform in the stopped words.

## The averaged estimate

Write $\nu_1=(Z_s)_\#\mu$ and $\nu_2=(Y_b)_\#\mu$. They have
uniformly bounded support and uniform $D$-Frostman constants.
For either law $\int_{-R}^R|\widehat\nu(\xi)|^2d\xi\ll R^{1-D}$
for $R\ge1$, by majorizing with a Gaussian, inverting and using
the ball bound on successive annuli. Apply Cauchy–Schwarz on a
fixed enlarged interval in space, with rapidly decaying tails,
then Cauchy–Schwarz in $a$ and Plancherel. This gives
$$
 \left(\int_{-C}^C N(a)\,da\right)^2
 \ll T^{-2}+\int_{|\xi|\asymp T}|\widehat\nu_2(\xi)|^2
       \int_{-C}^C|\widehat\nu_1(a\xi)|^2\,da\,d\xi
 \ll T^{-2}+T^{1-2D}.
$$
Choose $0<\beta<\min(1,\eta/(2(q+1)))$. This proves (3).
Take a smooth frequency cutoff equal to one near zero. Its
dyadically expanding truncations have summable $L^1$ increments
by (3), so their limit is the density. At a cutoff of radius $R$
the remaining tail costs $O(R^{-\omega})$ and a translation costs
$O(R|z|)$ by the kernel derivative. Balancing proves (1).
