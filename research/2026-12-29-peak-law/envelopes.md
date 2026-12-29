# Pathwise extremes

Let $R_n$ be either one-sided minimum gap in
[(15)](poisson.md#3-consequences) or the minimum of both.
Put $b=a$ for a single side, $b=2a$ for the two sides.
At the same heights as for [(13)](returns.md#2-a-counting-law-for-arbitrary-shrinking-widths)
and [(14)](poisson.md), $\pi_t$-almost surely,
$$
 \boxed{\quad
     \liminf_{n\to\infty}
        \frac{\log(b n R_n)}{\log\log n}=-1,\qquad
     \limsup_{n\to\infty}
        \frac{b n R_n}{\log\log n}=1 .
       \quad}                                                  \tag{16}
$$
Thus $\log R_n/\log n\to-1$. These are claims at a
fixed height for individual representations, as distinct
from convergence to the exponential distribution.

## 1. Smallest gaps

By (12) of the return estimates the noncentral gaps are
all strictly positive almost surely. For $c>1$ apply
the convergent part of (13) to
$1/(b j(\log j)^c)$ on the chosen sides, $j\ge2$
denoting distance. By monotonicity of these widths,
eventually $R_n$ is at least the corresponding width
at $n$, the finitely many early gaps being positive.
For $0<c<1$ the divergent part gives infinitely many
$n$ with $R_n$ at most this width. Take countable
sequences of $c$ tending to 1.

## 2. Upper bound for the largest normalized gaps

Fix $c>1,\lambda>1$ and set $n_j=\lfloor\lambda^j\rfloor$.
For all large $j$ use (14) with threshold
$c\log\log n_j/(b n_j)$, counting all the indices on
the chosen side or sides. The probability of no hit is
$$
                (\log n_j)^{-c}+O_t(n_j^{-\xi}),
$$
a summable sequence. For $n_j\le n<n_{j+1}$ we have
$R_n\le R_{n_j}$, giving a limsup bound $c\lambda$.
Send both parameters to 1 along sequences.

## 3. Matching lower bound

Fix $0<c<1$ and choose $p>1$ with $pc<1$. Use now
$n_j=\lfloor\exp(j^p)\rfloor$ and
$u_j=c\log\log n_j/(b n_j)$. Let $A_j$ be the event
that at distances in $(n_{j-1},n_j]$ no chosen site
has gap $\le u_j$. By (14),
$$
 \pi_t(A_j)=
     \exp\big(-c(1-n_{j-1}/n_j)\log\log n_j\big)
                              +O_t(n_j^{-\xi})
                          \sim j^{-pc}.
$$
There is $\delta>0$ so small that for large $J$ and
$J\le i<j\le (1+\delta)J$ one has
$n_i\ge n_j^{1-\zeta/2}$ and $u_i\le n_j^{-1+\zeta}$,
where $\zeta$ is from (14). Apply that estimate with
index bound $n_j$ to the two disjoint blocks, at most
four rectangles including signs, and to each separately.
It gives
$$
             |\pi_t(A_i\cap A_j)-\pi_t(A_i)\pi_t(A_j)|
                                  \ll_t n_j^{-\xi}.
$$
The sum of event probabilities in this range of $j$
is comparable to $J^{1-pc}$ and the variance of the
count is $O_t(J^{1-pc})$ by the covariance bound.
Chebyshev and summation for $J=2^k$ give infinitely
many occurrences almost surely.

Finally the probability of any gap at most $u_j$
among the first $n_{j-1}$ distances on the chosen
sides is summable in $j$. Use (14) with bound $n_j$,
getting an upper estimate
$$
              b n_{j-1}u_j+O_t(n_j^{-\xi}),
$$
and $n_{j-1}/n_j\ll\exp(-c'j^{p-1})$. Thus almost surely
for all sufficiently late occurrences of $A_j$ we
have $R_{n_j}>u_j$. Taking $c$ increasing to 1 proves
the lower bound. No independence between infinitely
many blocks was assumed.
