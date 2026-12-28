# Comparing variation to two finite distributions

Use [the prefixes](prefixes.md), $\pi(y)=q+\sigma r(1+y)$,
$\epsilon_n=2^{-n}$ and
$$
                 n_0=\lfloor\alpha\log_2(1/r)\rfloor .
$$
Decrease $\alpha$ also to be strictly smaller than the short-window
exponent $\kappa$. For a cap $u$ within $3r$ of $q$ let
$$
 \mu_{u,M}^\pm=\sum_v\ell_v^{d(u)}\delta_{F_v(0)}
$$
on the length-$M$ words passing respectively the $++$ or $--$ tests
of [the word estimates](../2026-12-28-absolutely/words.md).
At each site use the maximum ($++$) or the minimum ($--$) over
exterior tails in digits 1 through 4, and require that value to
be at most $u$. These words themselves use only 1 through 3.
For large $M$ both measures have mass between two fixed positive
constants, and on intervals of length $h\ge2^{1-M}$ they have mass
$O(h^{d(u)})$. Also $|d(u)-s|\ll r^{11/20}$ by (4) there.

Choose nonnegative smooth compactly supported kernels $\phi^\pm$.
Use $\phi^+$ supported on $[-1,1]$ and bounded below by 1 on
$[-1/2,1/2]$. Use $\phi^-\ge1$ on $[-4,4]$.
Write $\phi_R(x)=R\phi(Rx)$ and
$$
 B_{n,M}^\pm(z,u)=r^\delta\!
    \sum_{(U,V)\in\mathcal F_r^\pm}
       \left(\phi^\pm_{2^n}*
       (G_{UV})_*(\mu_{u,M}^\pm\otimes\mu_{u,M}^\pm)\right)(z).
$$
By (2) of the prefix count, integrated against the two measures,
uniformly for $-1/4\le z\le5/4$ and all large $M$,
$$
             B_{n_0,M}^-(z,u)\ll1,\qquad
             B_{n_0,M}^+(z,u)\gg1 .                          \tag{5}
$$
Here every terminal argument is in $[1/5,1]$ and
$r^\alpha\le\epsilon_{n_0}<2r^\alpha$. No convergence of the word
measures as $M$ tends to infinity is being used.

## Claim

Let $N\ge n_0$, $M=16N$ and $[a,b]$ the interval with endpoints
$\pi(y)$ and $\pi(y)\pm4r\epsilon_N$, $0\le y\le1$. Put $z$ such
that $\pi(z)=(a+b)/2$, extending the affine map. For small $r$
we have
$$
 B^+_{N,M}(z,a)
       \ll\frac{d(b)-d(a)}{r^P\epsilon_N}
       \ll B^-_{N,M}(z,b).                                   \tag{6}
$$
All constants are uniform even if $N/\log(1/r)$ is unbounded.
In particular the exponent on the **tail** weights remains $d(a)$
or $d(b)$ at all resolutions. We use $r^{2d(u)}\asymp r^{2s}$
on the two prefixes only.

## Upper bound

Take $L=O(\log(1/r)+N)$ large enough to contain either prefix
and its next $M$ digits. For every actual word of $X_b$ of length
$k>2L$ choose an actual extension. At an interior site with more
than $a$ in height, use the outer prefix property and then the
two actual length-$M$ tails. Both tails pass the $--$ test at $b$
by taking subwords and, on the left, reversing. Replacing their
terminal arguments by zero costs $O(r2^{-M})$ in height since
$\ell_U,\ell_V\asymp r$. Thus the scaled output differs from $z$
by less than $4\epsilon_N$.

Use exponent $d(b)$ on all the words. For each site the sum of
weights of words with this event is $O(T)$, where
$$
                 T=r^P\epsilon_N B^-_{N,M}(z,b).
$$
Indeed the two outer fragments beyond the selected prefixes
and tails sum to a bounded amount each by (1) of the word
estimates, at each fixed choice of cut lengths. The center and
two prefixes contribute at most $C r^{2s}$. The remaining weights
are counted by the two measures times the kernel majorant
$\epsilon_N\phi^-_{2^N}$. The sum over the **different** cuts is
already included in the prefix sum. Conversely for estimating $T$
from above, freeze one tail and use the interval mass estimate
and the derivative lower bound on the other, then the cardinality
bound on prefixes. Thus
$$
        T\ll r^P\epsilon_N^{11/20},\qquad TL=o(1)
$$
uniformly. If no interior site has this event, the inner word
of length $k-2L$ passes $--$ at $a$. Use (1) at $d(a)$ there,
its maximum possible scale $2^{1-k+2L}$, and (1) at $d(b)$ on
the ends. The pressure-zero length sum of actual words is at
least 1. Consequently
$$
          1\le C_1 k T+
              C_2 2^{(1-k+2L)(d(b)-d(a))}.
$$
If $T=0$ take $k\to\infty$. Otherwise use
$k=\lfloor(2 C_1 T)^{-1}\rfloor\gg L$ to obtain the upper bound
in (6).

## Lower bound

Take the inner prefixes. Use every pair of the two safe words
at $a$ whose scaled output lies in $[z-\epsilon_N,z+\epsilon_N]$.
This defines a finite marked word with left arm reversed and
right arm in reading order. Under arbitrary ternary exteriors
the center stays strictly between $a$ and $b$, since the
truncation error is $O(r2^{-M})=o(r\epsilon_N)$. Every other
site in the prefix block is below $4.099131<a$. The remaining
sites are at most $a$ by $++$ safety. Let $p_*$ be the sum of
the $\ell^{d(a)}$ weights over these recipes. By bounded distortion,
the kernel support and supremum, and the same one-tail upper estimate,
$$
 r^P\epsilon_N B^+_{N,M}(z,a)\ll p_*
       \ll r^P\epsilon_N^{11/20}.
$$
All marker lengths are at most $2L+1$, and $p_* L=o(1)$.

Take concatenations of any number $j$ of pairs of a nonempty
$++$ word at $a$ and a marker, completed by infinite 2s. They
are in $X_b$. Exactly the marker centers have height $>a$.
Given the concatenation these positions determine $j$. At each
such center the two prefix lengths have boundedly many choices,
since both prefix scales are in a fixed ratio band about $r$.
Once these are chosen the next $M$ digits in each direction are
specified, the marker extents are known, and the intervening safe
words are fixed. Therefore the number of parses is at most $C_0^j$,
with no dependence of $C_0$ on $r,N$.

At exponent $d(a)$ apply a penalty $e^{-\lambda l}$ for length
$l$. The safe-word series is at least $c_0/\lambda$ for small
$\lambda>0$ by the uniform lower mass. The marker series is at
least $p_*e^{-\lambda(2L+1)}$. The series for actual words in
$X_b$ dominates the sum of positive powers of
$$
  C_0^{-1}4^{-2d(a)}(c_0/\lambda)p_* e^{-\lambda(2L+1)}
$$
by the scale product inequality. When $p_*>0$ choose
$\lambda=c_1p_*$ with $c_1>0$ sufficiently small. The series
diverges, so pressure at $d(a)$ in $X_b$ is at least $\lambda$.
Its slope in absolute value is at most $\log 25$. This gives
the lower bound in (6), trivial also for $p_*=0$.
Moreover any positive lower kernel sum here yields a periodic
witness with just one maximum in its period by repeating a
selected marker. A shorter period would repeat the maximum.
