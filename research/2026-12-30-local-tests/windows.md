# A local limit with both terminal derivatives prescribed

This is an analytic refinement of the
[uniform smoothing proof](../2026-12-28-slices/renewal.md).
We give the details because a limit on fixed frequency bands, or
an estimate on the probability of two terminal windows, would not
suffice at the resolution of a single pair of cylinders.

## Setup and assertion

Use one of the even block systems there, after the same fixed
grouping for the renewal theorem. Its alphabet is a finite list of
distinct equal-length even words with positive Bernoulli
probabilities. The maps are $F_i$ and the attractor and probability
are $\mathcal C,\mu$. For every word $w$ write $p_w$ for its
probability, and assume
$$
 p_w\le |F_w([0,1])|^D,\qquad 1/2<D<1 .
$$
In particular $\mu$ is $D$-Frostman. Write
$\sigma(w,x)=-\log F_w'(x)$. We use exactly the renewal formula
(2) of the linked proof with mean increment $\chi$, error
$O(e^{-\eta k}\|\cdot\|_{1,q})$, uniform for starts in $[0,1]$.
The external ingredients used there are
[Algom, Rodriguez Hertz and Wang, Claim 2.1](https://arxiv.org/pdf/2306.01275v2#page=6)
for fixed grouping and [Theorem 3.1 and the proof of Proposition 3.2](https://arxiv.org/pdf/2306.01275v2#page=33)
for renewal, with the mixed derivative norm as explained in the
linked proof. All single-letter increments lie between two positive constants.
All $\sigma(w,\cdot)$ have first derivative uniformly bounded.
The real maps $f_1,f_2$ on $[0,1]$ have $C^2$ norm bounded and
$|f_j'|$ bounded below by a positive constant. Translations may
also be taken outside the sum. Let $p$ be the density of
$f_1(\xi)+f_2(\xi')$ for independent $\xi,\xi'\sim\mu$.

Fix nonnegative smooth bumps $\phi,\omega$ supported in $[-1,1]$
with integrals one. Write $b_\epsilon(s)=\epsilon^{-1}b(s/\epsilon)$.
For $u$ large, $x_j\in[0,1]$ and $|u_j-u|\le a u$, use
$$
 \epsilon=e^{-a u},\quad h=e^{-(1+a)u},\qquad
 \nu_j=\chi\sum_w p_w
  \phi_\epsilon\big(\sigma(w,x_j)-\log|f_j'(F_w(x_j))|-u_j\big)
                         \delta_{f_j(F_w(x_j))}.
$$
Thus the derivative measured is that of the **whole** map $f_j F_w$
at the prescribed endpoint, and the word lengths may vary.

**Proposition.** There are $\kappa,a_0>0$ such that, uniformly for
$0<a\le a_0$ and all indicated parameters,
$$
 \left\|\omega_h*\nu_1*\nu_2-p\right\|_1\ll e^{-\kappa u}.             \tag{2}
$$
One can first fix $\kappa$ and then take $a$ arbitrarily small.
In particular we gain a power in resolution beyond the nominal
cylinder scale $e^{-u}$.

## Low bands

For fixed small $c>0$ we first consider a smooth low frequency
cutoff at $R_0=e^{c u}$. Renewal at $u_j$, with the derivative
shift in the test, gives total masses $1+O(e^{-\eta u_j}
\epsilon^{-(q+2)})$. It also gives
$$
   |\widehat\nu_j(\xi)-\widehat{(f_j)_\#\mu}(\xi)|
       \ll e^{-\eta u_j}\epsilon^{-(q+2)}(1+|\xi|).
$$
Indeed the integral in the time variable cancels the window and
the factor $\chi$ cancels the renewal coefficient. At low
frequencies the extra factor $\widehat\omega(h\xi)$ costs
$O(h|\xi|)$. Integrate in frequency to bound the sup norm after
the cutoff and use rapid decrease of the rescaled kernel away
from a fixed enlarged support in space. This bounds the $L^1$
error by an exponentially decreasing function of $u$, with
exponent independent of sufficiently small $a$. Here $c$ is
fixed first, for instance $0<c<\min(1,\eta)/10$.

By (3) in the linked proof $p$ itself has $L^1$ tail
$O(R_0^{-\omega_0})$ for some $\omega_0>0$. We next estimate
annular pieces of the discrete law. Use
$\psi_R=R\psi(R\,\cdot)$ with $\widehat\psi$ smooth and supported
in a fixed annulus, chosen as the difference of successive
dyadic cutoffs. Choose a fixed $\beta>0$ with
$$
             \beta<\min(1,\eta/(2(q+1))) .
$$
Consider
$$
 R_0\le R\le e^{(1+b)u},\qquad R=e^{(2+\beta)k},\quad
 \delta=e^{-k},\quad T=R\delta^2=e^{\beta k}.
$$
We shall take $b>0$ sufficiently small, independently of $a$,
then $a$ sufficiently small compared with $b$. In particular
$u_j-2k\gg u$ in this range. The target is an exponential bound
for $\|\psi_R*\nu_1*\nu_2\|_1$.

## Cutting before the terminal test

Write $f=f_1$, $g=f_2$. Fix $x_0\in[0,1]$. A stop of size $r$
uses the first cylinder of length $\le r$, hence length $\asymp r$.
On the second arm write the word as $B l'$ with $B$ a stop of size
$\delta^2$. The actual word in $\nu_2$ reaches this stop, by
bounded distortion and $u_2-2k\gg u$. Translate by $gF_B(x_0)$
and divide lengths by $\delta^2$ to use
$$
 Y_B(z')=(gF_B(z')-gF_B(x_0))/\delta^2.
$$
Keep the terminal weight exactly, inside the sum on $l'$.

On the first arm use $v i s l$, with one letter $i$ and $s$ a
stop of size $\delta$ after $vi$. Put $z_l=F_l(x_1)$, $z=F_s(x_0)$,
$z_*=F_s(z_l)$. As in the smoothing proof let
$$
 W_{i,z_*}(t_*)=\vartheta(t_*+\sigma(i,z_*))-\vartheta(t_*),
 \qquad t_*=\sigma(v,F_i(z_*))-k
$$
with $\vartheta$ a smooth nondecreasing transition from 0 to 1
on $[0,1]$. Multiply by this weight and sum over such splittings
of the first word. This is exact. The telescoping sum reaches 1
before the terminal time and every contributing split has enough
letters left to reach $s$, since $\sigma(sl,x_1)=u_1-k+O(1)$.
The supports of $W$ are in a fixed bounded interval.

Replace $z_*$ by $z$ in $W$ and in its argument. Write
$t=\sigma(v,F_i(z))-k$, $y_0=F_vF_i(z)$. In the first terminal
weight replace the argument of $\phi_\epsilon$ by
$$
      \sigma(sl,x_1)+\sigma(i,z)+k-u_1+B_0,\qquad
                 B_0=t-\log|f'(y_0)| .                         \tag{3}
$$
Both replacements change the respective arguments by $O(\delta)$.
Finally, with $Z_s=(F_s-z)/\delta$,
$$
 fF_vF_iF_s(z_l)
     =f(y_0)+\delta^2 A Z_s(z_l)+O(\delta^3),
 \qquad A=f'(y_0)e^{-t}F_i'(z).
$$
Here $Z_s,Y_B$ are uniformly bi-Lipschitz on $[0,1]$ with
bounded images.

For the error estimates all potentially contributing suffixes
satisfy
$$
 |\sigma(l,x_1)-(u_1-2k)|\le C,\qquad
 |\sigma(l',x_2)-(u_2-2k)|\le C .                              \tag{4}
$$
For each of these families the unweighted sum of word probabilities
is bounded, by prefixing random independent letters to the starting
point and counting visits of the strictly increasing cocycle to a
bounded interval. This argument applies also to $v$ for fixed
$i,s$, since $|t|\le C$ after widening the support slightly.
The stopping words $s,B$ each have total probability one. Thus
the two weight replacements and the Taylor error after convolution
cost at most
$$
           C(\epsilon^{-3}\delta+\epsilon^{-2}T\delta)
$$
in $L^1$. We may sum over all factorizations just described in the
replaced expression. Any additional nonzero term obeys the same
widened supports and is covered by these error estimates.

## Separating the window from the slope

The important extra issue is the dependence on $B_0$ in (3).
Round $B_0$ to a grid of step $e^{-4a_0u}$ in its fixed bounded
range,
so the cost is $O(e^{-4a_0u}\epsilon^{-3})=O(e^{-a_0u})$.
Fix $i,s,B$ and a grid value $B_1$. Make a measure $\lambda_1$
on $Z_s(z_l)$ with masses $p_l$ times the terminal weight
$\chi\phi_\epsilon$ using (3) with $B_1$ fixed. Make $\lambda_2$
on $Y_B(F_{l'}(x_2))$ with masses $p_{l'}$ times the actual
second terminal weight. They have mass $O(\epsilon^{-1})$.
Neither measure involves $v$. Put
$$
 N(a')=\|\psi_T*((a'\operatorname{id})_\#\lambda_1*
                                      \lambda_2)\|_1.
$$
After discarding translations by the triangle inequality, each
$v$ contributes at most $W_{i,z}(t)N(A)$ times its probability,
for its rounded value. Bound the sum by **summing over the entire
grid**, dropping the rounding condition at every value. This
uses nonnegativity. In particular there is no discontinuous
indicator in the renewal test.

For one grid value, $N$ is $O(\epsilon^{-2})$ and
$O(T\epsilon^{-2})$-Lipschitz by the translated kernel bound.
Smooth in $a'$ at scale $T^{-2}$, at cost $O(\epsilon^{-2}T^{-1})$.
The mixed norm of the resulting test $W_{i,z}(t)N(A(y_0,t))$
is $O(\epsilon^{-2}T^{2(q+1)})$. Apply renewal at $k$ starting
at $F_i(z)$. In the main integral change variables from $t$ to
$A$, whose absolute derivative is bounded below. The result is
bounded by
$$
 C\left[\epsilon^{-2}(T^{-1}+e^{-\eta k}T^{2(q+1)})
                    +\int_{-C}^C N(a')\,da'\right].           \tag{5}
$$

## Finite resolution in the averaged estimate

For $r\ge T^{-1}$ a ball of radius $r$ has $\lambda_j$ mass at most
$$
  C\epsilon^{-1}(r+e^{-(u_j-2k)})^D
     \le C\epsilon^{-1} e^{D(a+b)u} r^D .                       \tag{6}
$$
Indeed (4) puts the suffix cylinders at comparable lengths. Along
each infinite word their multiplicity is bounded, since the scale
drops uniformly per letter up to a bounded distortion factor.
Each contributing cylinder, mapped by the corresponding normalized
map, lies inside the indicated enlarged ball. Sum its Bernoulli
mass and use the Frostman bound. For the last inequality use
$\log T+2k=\log R\le(1+b)u$. No small-ball estimate below $1/T$
for these atomic measures is required.

A Gaussian majorant and (6) give
$\int_{-C T}^{C T}|\widehat\lambda_j(\xi)|^2d\xi
 \ll\epsilon^{-2} e^{D(a+b)u}T^{1-D}$.
As in the averaged estimate of the smoothing proof, apply
Cauchy–Schwarz on a fixed enlarged support, use the rapidly
decreasing tails of the kernel, and then integrate in $a'$:
$$
 \begin{aligned}
 \left(\int_{-C}^C N(a')\,da'\right)^2
 &\ll\epsilon^{-4}T^{-2}+
       \int_{|\xi|\asymp T}|\widehat\lambda_2(\xi)|^2
        \int_{-C}^C|\widehat\lambda_1(a'\xi)|^2\,da'\,d\xi\\
 &\ll\epsilon^{-4}(T^{-2}+e^{2D(a+b)u}T^{1-2D}).
 \end{aligned}
$$
With $k\ge c u/(2+\beta)$, choose $b$ so small that
$D b < \beta c(D-1/2)/(2(2+\beta))$ and $b<\beta/4$.
Then choose $a_0<b/2$ sufficiently small. Even multiplying (5)
by $O(e^{4a_0u})$ grid values, all the bounds above are
$O(e^{-\kappa_1 u})$ with $\kappa_1>0$ independent of $a$.
Summing with the probabilities of $i,s,B$ preserves the estimates.

Convolution by $\omega_h$ does not increase these norms. The
dyadic bands above $e^{(1+b)u}$ cost $O((hR)^{-2})$ each,
by writing the annular kernel as a scaled second derivative
and using the bounded total masses. This is summable with
exponential decay in $u$. There are only $O(u)$ intermediate
bands. Together with the low bands this proves (2).

## Simultaneous choices on a compact set of targets

Assume the whole image lies in the interior of $[0,1]$ as in the
[compact set proof](../2026-12-28-slices/compact.md). Fix $a>0$
much smaller than the uniform $\kappa$ and $a_0$. There is a
compact set of targets of uniformly positive measure with the
same dyadic rejection conclusion as there, on which for **every**
large integer $u$, every $x_j\in[0,1]$, every $|u_j-u|\le a u$
and every $|z|\le e^{-u}$ there are words $w_1,w_2$ satisfying
$$
\begin{aligned}
   &\left|\log |(f_jF_{w_j})'(x_j)|+u_j\right|\le 2\epsilon,\\
   &|f_1F_{w_1}(x_1)+f_2F_{w_2}(x_2)-t-z|\le 4h .
\end{aligned}                                                     \tag{7}
$$
For each joint specification at least
$\gg\exp((2D-1-6a)u)$ pairs can be taken with mutually
incomparable words on **each** axis, provided $a$ is small enough.
The dimension conclusion of the compact set proof is preserved.

Here are details to justify the universal quantifiers. In (2)
take grids of steps $e^{-3au}$ for both $x_j$ and both $u_j$,
and $h/4$ for $z$, including endpoints. Their product has
$O((1+u)^2e^{13au})$ points. At each grid point the density
$\omega_h*\nu_1*\nu_2$ translated by $z$ in the argument also
approximates $p$ with exponentially small $L^1$ error, by its
translation modulus. Reduce $\kappa$ if needed to include this
bound. Let $m(u)$ be the first level with $2^{-m(u)}\le h$.
At levels $m(u)$ reject, in addition to the earlier tests,
cells where **any** such translated density averaged on the
cell differs from the average of $p$ by more than $1/12$.
The cost is exponentially small in $u$ by (2) and the grid
count. Start these rejections sufficiently late. In the compact
set proof total kept length stays uniformly positive and the
tail of rejection lengths still decreases exponentially by
level. Thus the sum of $s$-powers over all rejected cells is
bounded by a uniform $\theta<1$ for some $s<1$. On surviving
addresses each average of $p$ at these levels is at least
$1/3$ by the original tests.

Consequently the grid-point smoothed law has average at least
$1/4$ in the cell. A pair contributing there satisfies the
value condition with $2h$ error and derivative conditions with
$\epsilon$ error. Changing to the specified parameters costs
at most another $2h$ and $\epsilon$, by bounded log distortion
and the upper derivative bound $O(e^{-(1-a)u})$ for the
contributing words. Each term in the average is at most
$$
          C h^{-1}\epsilon^{-2}e^{-2D(1-a)u}
               \le C\exp(-(2D-1-5a)u).
$$
The individual cylinder lengths on the two axes are
$\asymp e^{-u_1},\asymp e^{-u_2}$ respectively.
For a **fixed** first word, the second values
are confined to a single interval of length $O(h)$, which is
$O(e^{-u_2})$, so only a bounded number occur. The same holds
in the other direction. Among comparable lengths any word also
has only a bounded number of comparable-by-inclusion words,
by uniform contraction. Greedy deletion gives the asserted
lower bound, with slack in its exponent.
