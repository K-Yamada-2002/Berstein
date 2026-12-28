# Moving the cap along the evaluation point

Use the constants and uniform annular kernels of
[smoothing.md](smoothing.md). For $N\ge n\ge1$, set $R=2^n$ and
$M=16N$. Let $u=u(x)$ be **any measurable** map on $[A,A+1]$
into that interval satisfying $|u(x)-x|\le R^{-1}$.
For any shift $i$ there is a bound
$$
 \int_A^{A+1}\left|
   (\psi_R*\mu_{u,M}*\mu_{u,M})(x-i)
                   \right|\,dx \ll R^{-\gamma}                 \tag{7}
$$
with some $\gamma>0$ independent of $i,n,N$ and the map.
A fixed-cap estimate alone would not justify the moving evaluation.

Let
$$
 m=5n,\quad L=M-m,\quad
 \kappa=\frac{\eta}{16(1+\log_2 A)},\quad
 \epsilon=\kappa/8,\quad b=\lfloor\kappa n\rfloor,\quad W=R^{-\epsilon}.
$$
Work at sufficiently large $n$. Replacing every atom $x_{vz}$,
$|v|=m$, $|z|=L$, by $x_v$ costs $O(R^2 2^{-m})$ pointwise in
the integrand by the sup norm of the derivative and the mass bound.
Write the resulting measure as
$$
 \widetilde\mu_u=\sum_v m_v(u)\delta_{x_v},\qquad
 m_v(u)=1_{v\in\mathcal V_m(u)}w_u(v)
  \sum_{z\in\mathcal V_L(u)}
    w_u(z)(1+r_v x_z)^{-2s(u)}1_{vz\in\mathcal V_M(u)} .
$$
Partition $[A,A+1]$ into $O(W^{-1})$ intervals $J$ of length at
most $W$. In each use $t=\min(A+1,\sup J+W)$, so $0\le t-u\le3W$.
Set $\omega_v=1_{v\in\mathcal V_m(t)}w_t(v)$ and
$\omega=\sum_v\omega_v\delta_{x_v}=\mu_{t,m}$.

## A positive error bound for the whole bin

For a word $\sigma$ of length $b$ put
$$
 B_\sigma(u)=\sum_{z\in\mathcal V_L(u)}
       w_u(z)(1+r_\sigma x_z)^{-2s(u)}
       1_{\sigma z_{[1,b]}\in\mathcal V_{2b}(u)} .
$$
These coefficients are bounded by (1) of [words.md](words.md),
even if $N$ is arbitrarily large compared with $n$. Write $\sigma(v)$
for the last $b$ letters of $v$. We will prove
$$
 m_v(u)\le C\omega_v,\qquad
 |m_v(u)-\omega_v B_{\sigma(v)}(u)|\le e_v,\qquad
                   \sum_v e_v\ll n W^D,                     \tag{8}
$$
where the $e_v$ are **simultaneous** nonnegative bounds for
all $u$ in the bin's allowed range.

First, for any word of length $\le m$, (4) and the lower scale
bound imply
$$
             1\le w_u(v)/w_t(v)\le 1+C n W^D.
$$
We never use this comparison on length $L$. The first assertion
in (8) follows. Changing the prefix exponent in $w_u(v)$
and using $r_{\sigma(v)}$ in place of $r_v$ gives simultaneous
error bounded by $C(nW^D+2^{-b})\omega_v$.
Dropping the membership test on $v$ at $u$ in favor of the test
at $t$ adds at most $C\omega_v$ on words with some
$h_j^-(v)\in[t-3W,t]$. Their total $\omega$ weight is
$O(nW^D)$ by (2) on the longer arm of each site.

It remains to allow the short join test in place of full
compatibility. We only need to consider $v,z$ passing their own
tests at $u$ and the short join test, with a site failing in $vz$.
Consider three cases as in (3). Use $2^{-b/2}\ll W$.

1. A site in $v$ with $j\ge b/2$ intervening digits up to the
   join has $h^-_i(v)\in[t-CW,t]$. Use the same exceptional
   prefix estimate as above.
2. For sites in $z$ with $j\ge b/2$ intervening digits the sum
   of the offending $z$ weights for each $u$ is
   $O(2^{-Db/2})$ by (2) at $u$, summing distances $j$ from
   the join as in (3). Thus one may use
   $C2^{-Db/2}\omega_v$ for **every** $u$. No union of bad
   length-$L$ words over the parameter range is required.
3. At a nearer site the minimum in $\sigma(v) z_{[1,b]}$ lies
   in $[t-CW,t]$. Factor off $a=z_{[1,b]}$, compare its weight
   with $w_t(a)$ and sum the untested remainder by (1) at $u$.
   A simultaneous error bound is therefore
   $$
      C\omega_v\sum_{a\in\mathcal V_b(t)}w_t(a)
      1_{\{\text{such a near site in }\sigma(v)a\}} .
   $$
   Summing in $v$ gives $O(bW^D)$. Indeed split off the first
   $m-b$ letters by (1), then for each tested site use (2) on
   the segment of length at least $b/2-O(1)$ going away from
   the join in its own half. Sum the other fragments by (1).
   Both the tested location and the target interval now use
   parameters independent of $u$.

Adding these bounds proves (8). Bounding only the total variation
error separately at each $u$ could lose a factor $R$ upon evaluation.


## Summation

Let $E=\sum e_v\delta_{x_v}$. Replacing both factors by
$\sum_v\omega_v B_{\sigma(v)}(u)\delta_{x_v}$ costs pointwise
at most $C(|\psi_R|*E*\omega)(x-i)$ by (8).
For each atom of $E$, the portion of $\omega$ whose sum with
it lies within $W$ of $J-i$ has mass $O(W^D)$ by (2).
Integrate in $x\in J$ using $\|\psi_R\|_1=O(1)$ there.
For sums farther away use Schwartz decay and $RW=R^{1-\epsilon}$.
Thus the error integrated on the bin is at most
$O(n W^{2D}+R^{-3})$.

In the main expression, sum over the two suffixes. After taking
absolute values the coefficients are uniformly bounded and (5)
applies to the two measures at parameter $t$ with their indicated
suffixes. This costs $O(A^{2b}R^{-\eta})$ per bin. Consequently
the integral in (7) is
$$
 \ll R^{2}2^{-m}
   + W^{-1}\left(n W^{2D}+R^{-3}+A^{2b}R^{-\eta}\right)
 \ll R^{-\gamma},\qquad \gamma=\epsilon(2D-1)/2>0.
$$
Here $2\kappa\log_2 A+\epsilon<\eta/2$ and $D>1/2$.
This finishes the proof of (7).


## A maximal version

There is a useful strengthening. Allow $M$ to run over **all**
integers $\ge16n$. Allow $\psi=\psi_\lambda$ for $0\le\lambda\le1$,
a continuously differentiable family for which the functions and
their parameter derivatives satisfy the same uniform Schwartz
and annular support bounds. Partition $[A,A+1]$ into dyadic cells
$C$ of length $1/R$. For any fixed $K<\infty$ the sum
$$
 \sum_C |C|\!
  \sup_{\substack{y\in C,\ u\in[A,A+1],\ |u-y|\le K/R\\
                   M\ge16n,\ 0\le\lambda\le1}}
  \left|((\psi_\lambda)_R*\mu_{u,M}*\mu_{u,M})(y-i)\right|
                   \ll_K R^{-\gamma}                         \tag{9}
$$
holds with the same $\gamma$.

Indeed group adjacent cells into bins of length $\le W$,
using $O(1/W)$ bins. For large $n$ the same cap $t$ works.
In (8) the $e_v$ are independent even of $M$. The estimates
for the long suffix use only the lower bound for its length.
For the error estimate in each cell, replace the kernel
majorant by $C'R(1+R|x|)^{-10}$, increasing $C'$ to absorb
any translation by $\le R^{-1}$. Its tail on distances
$\ge W$ suffices for the error $O(R^{-3})$ on a bin.
For the main term the coefficients can depend arbitrarily
on $y,u,M$. They are dropped after taking the sum over
suffixes, leaving only functions
$$
        f_\lambda=(\psi_\lambda)_R*\omega^{(1)}*\omega^{(2)}
$$
for fixed restrictions of $\omega$. For any fixed parameter,
$$
 \sum_C |C|\sup_{y\in C}|f_\lambda(y-i)|
  \le\|f_\lambda\|_1+R^{-1}\|f_\lambda'\|_1\ll R^{-\eta}
$$
by (5) for $\psi_\lambda$ and its spatial derivative.
The same bound holds for $\partial_\lambda f_\lambda$.
Apply the fundamental theorem of calculus from $\lambda=0$
and integrate that last bound to take the supremum in $\lambda$.
Use these estimates separately for each suffix pair in each
bin. This proves (9), using a finite sum of cell suprema and
requiring no measurability assertion for an uncountable supremum.


## Extension to rescaled intervals and safe tails

The same (9) holds on $[0,1]$ with the following replacements.

* Use $\mu_{u,M}^{ab}$ on each arm (possibly with different
  end signs), pushed forward by $f,g$ as in the extensions of
  [smoothing.md](smoothing.md). Use zero-integral Schwartz
  kernels, including the parameter derivative if it is used.
* Replace $|u-y|\le K/R$ by $|u-\pi(y)|\le K/R$, where
  $\pi:[0,1]\to[A,A+1]$ is Lipschitz with a fixed upper bound
  on its Lipschitz constant. In the cell supremum the convolution
  may also be evaluated at $y-i+\tau$, $|\tau|\le K/R$.

Here are the details to ensure uniformity. In each bin replace
$t$ by $\min(A+1,\sup_J\pi+W)$. The difference of caps is still
$O(W)$. In (8) replace the prefix membership by $a-$, the
length-$L$ test by $-b$ (here $b$ denotes an end sign), and
the full test by $ab$. Leave the short join test at $--$.
Equation (10) of the word estimates and the observations after
it justify all three error cases, including the changed prefix
membership, which still fails at a single extremal-height test.
Replace the atoms by $f(x_v)$ or $g(x_v)$. The truncation and
interval mass estimates are preserved by the derivative bounds.
Use the separate errors $E_1*\omega_2$ and $\omega_1*E_2$,
and the extended (5). Finally, enlarging the cell supremum to
its $K/R$-neighborhood costs a bounded factor since the enlarged
cells have bounded overlap. This proves the extensions.
