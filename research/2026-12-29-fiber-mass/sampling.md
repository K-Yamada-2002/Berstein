# An estimate for counts with an extra test at the cylinder scale

Fix $4\le b\le4.39$, $s=d(b)$, and put $g_b$ equal to the
density of $3+\kappa_b*\kappa_b$, meaning translation by 3.
This density has a uniform power smoothing bound in $L^1$
by [(3)](conditional.md#1-restricting-the-root-calculation)
for the free law. Take $r$ small. For an open word
$U\in\mathcal V(b)$ write
$$
       q_U=(\ell_U/r,\rho_U,(-1)^{|U|}),\qquad
       x_U=F_U(0),\quad \rho_U=x_{U^{\rm rev}} .
$$
Fix $0<c_1<c_2<\infty$ and $C_0>0$. Use a nonnegative
Lipschitz function $\Phi(q,q',u)$ supported where both
scale coordinates are in $[c_1,c_2]$, $|u|\le C_0$, with
$\sup_{q,q'}\int\Phi(q,q',u)\,du\le C_0$.
It may depend on $b,r$. Define the real function
$$
    A_{b,r}(t)=\sum_{U,V\in\mathcal V(b)}
          (\ell_U\ell_V)^s\, r^{-1}
          \Phi\left(q_U,q_V,\frac{t-3-x_U-x_V}{r}\right).
$$
There exist $\nu,c>0$ such that if
$\|\Phi\|_{\rm Lip}\le C_0 r^{-\nu}$ then
$$
                \|(A_{b,r}-C g_b)_+\|_1\ll r^c,                \tag{5}
$$
with uniform constants. In particular the bound on the main
term uses the **integral** of the small-scale test even when
its supremum grows. We will use this to estimate powers of
conditional densities.

## 1. Averaging with a joint weight

Put $D=21/40$. If a signed measure $P$ has bounded support
in the plane and its variation has mass at most $C h^{2D}$
on squares of side $h\ge1/T$, with $T\ge1$, then
$$
 N(a)=\|\psi_T*(a x+y)_*P\|_1,\qquad
           \int_{-C'}^{C'} N(a)\,da\ll T^{1/2-D},              \tag{6}
$$
for every fixed smooth compactly supported kernel $\psi$
of integral zero and fixed $C'$. Also $N$ has Lipschitz
constant $O(T)$. To prove it, insertion of a Gaussian
majorant and the square bound give
$$
    \int_{|\zeta|\le C''H}|\widehat P(\zeta)|^2d\zeta
              \ll H^2\max(H^{-1},T^{-1})^{2D},\qquad H\ge1 .
$$
Indeed integrate $O(H^2 e^{-cH^2|x-y|^2})$ against the two
variation measures, splitting at radius $1/H$ and geometrically
beyond. On each dyadic frequency band $|\xi|\asymp H$ use
$(a,\xi)\mapsto(a\xi,\xi)$, with Jacobian $|\xi|$, and
multiply by $|\widehat\psi(\xi/T)|^2$. For $1\le H\le T$
this costs $O((H/T)^2 H^{1-2D})$ in the averaged squared
$L^2$ norm. For $H>T$ the cost is $O((T/H)^4 H T^{-2D})$,
and the unit band costs $O(T^{-2})$. Sum and use bounded
output support and Cauchy–Schwarz for (6). The Lipschitz
estimate follows by translating the kernel. We will allow
a weight depending jointly on the two coordinates before
projection, so a product factorization after weighting
is unnecessary.

## 2. A frequency band before the last scale

Use the slope constants of the
[finite-word estimate](../2026-12-28-absolutely/slopes.md),
$c_*=\lceil\log_2 25\rceil$, $\beta=1/(10000c_*)$.
Fix a small $\epsilon>0$ for the lower cutoff, and
$\omega=\beta/1000$. We show for $R=2^n$ in the range
$r^{-\epsilon}\le R\le r^{-1-\omega}$,
$$
       \|\psi_R*A_{b,r}\|_1\ll R^{-\eta}\|\Phi\|_{\rm Lip}       \tag{7}
$$
for some fixed $\eta>0$. The implied constant may depend on
$\epsilon$. By homogeneity take the norm on the right to
be 1 for the proof. Integrate in $u$ over its fixed compact
support, absorbing the translation $3+r u$ in the norm.
It suffices to estimate each weighted sum of centers before
translation, with weight $\Phi(q_U,q_V,u)$.

Set
$$
  \delta=R^{-1+\beta},\quad \rho=R^{-2\beta/3},\quad
  T=R\delta\rho=R^{\beta/3},\quad
  m=\lfloor\beta n/(10c_*)\rfloor .
$$
Then $r/(\delta\rho)\le R^{-\beta/3+\omega}$.
Stop $U=P v$ at first scale $\ell_P\le\delta$ and $v$
at first prefix $j$ of scale $\le\rho$. Stop $V$ at first
prefix $k$ of scale $\le\delta\rho$. Both original scales
are comparable to $r$, so all stops exist, and
$n/(2c_*)\le |P|\le n+2$, $|j|>2m$ for large $n$.
Also $\ell_v\asymp r/\delta$. We may include all $v$
in a fixed sufficiently large band about this scale
with the cutoff imposed by $\Phi$. Similarly include
$V$ in a fixed band about $r$.
All scale sums of open weights on the three lists $P,j,k$
are bounded.

Make the following replacements in the first arm.

* Replace $P v\in\mathcal V(b)$ by separate membership
  for $P,v$ and the minimum test on the $m$ digits on each
  side of the join. This last test depends only on $P,j$.
  The [interface estimate](../2026-12-28-absolutely/words.md#3-concentration-and-an-interface-test)
  costs $O(m2^{-11m/40})$ per pair of lengths, by the
  product upper bound. There are $O_\epsilon(n^2)$ choices
  since all lengths are $O(\log(1/r))$.
* We have
  $$
       \ell_U=|F_P'(x_v)|\ell_v,\qquad
       |\rho_U-\rho_v|\le\ell_v .
  $$
  In $\ell_U^s=\ell_P^s\ell_v^s(1+\rho_P x_v)^{-2s}$
  replace $x_v$ by $x_j$ in the last factor, now a bounded
  scalar for $P,j$. In the scale coordinate of $q_U$ replace
  $|F_P'(x_v)|$ by $\delta|a|$ for $a=F_P'(x_j)/\delta$.
  These changes, and using $\rho_v$ in place of $\rho_U$,
  cost $O(\rho+r/\delta)$ in total, by the scale sums and
  $|F_P''|\ll\delta$. Keep parity exactly.
* At a fixed length of $P$ split $|a|\in[1/100,1]$
  into bins of width $T^{-\theta}$, $0<\theta<D-1/2$,
  and replace $|a|$ **in the weight only** by a bin
  representative. This costs $O(T^{-\theta})$ after
  summation. In the point being projected use
  $$
        x_U=F_P(x_j)+\delta a(x_v-x_j)+O(\delta\rho^2).
  $$
  Translation of the kernel costs $O(R\delta\rho^2)$ in
  total. The second term retains the true signed slope.

At fixed $j,k$, bin, length of $P$ and value of $u$, take
the weighted joint law of
$$
               ((x_v-x_j)/\rho,\ (x_V-x_k)/(\delta\rho))
$$
using the remaining $\Phi$ weight, times
$\ell_v^s\ell_V^s/(\ell_j^s\ell_k^s)$. Use $v,V$ in
their open families and bands with the indicated stops.
This law is independent of $P$ since its parity is known
and only the bin of its derivative enters the weight.
The join test and the scalar for $P,j$ are used outside
this law.

Its variation obeys the square bound of (6). In either
coordinate, ignoring the weight, mass on an interval of
width $h\le1$ is
$$
            O\left(\max(h,r/(\delta\rho))^s\right).
$$
Indeed the normalized displacement after the stop is a
uniformly bi-Lipschitz function of the following fraction,
by the derivative bounds. The remaining words have scales
comparable to $r/(\delta\rho)$, and stopping at the interval
scale if larger, then summing the remaining suffixes in
boundedly many scale bins gives the stated estimate.
The product upper bound removes the fixed stop weights.
For $h\ge1/T$ this is $O(h^D)$ since
$s\ge11/20$ and $(11/20)(1-3\omega/\beta)>D$.
This use of a slightly smaller exponent permits frequencies
just beyond the reciprocal cylinder length.

Translate by the two centers and dilate by $1/(\delta\rho)$
inside each norm. The bound for the triple is now
$C\ell_P^s\ell_j^s\ell_k^s N(a)$ from (6).
The [slope estimate](../2026-12-28-absolutely/slopes.md)
bounds the mass in $P$ at one length on each interval
of width $T^{-2}$ by $O(T^{-2})$. Compare suprema of $N$
with averages there at cost $O(T^{-1})$ by its Lipschitz
bound. Sum the weights in $j,k$ and allow all $O(nT^\theta)$
length and bin choices. The cost
$O(nT^\theta(T^{1/2-D}+T^{-1}))$ and all previous errors
prove (7).

## 3. Higher and lower frequencies

Take a nonnegative compactly supported smooth mollifier
$\varphi$ of integral one. Choose a dyadic $R_0\asymp
r^{-\epsilon}$, $R_0\ge r^{-\epsilon}$. Sum (7) for successive
mollification differences up to a dyadic cutoff comparable
to $r^{-1-\omega}$. Above this cutoff use directly the
$L^1$ error of mollifying the rescaled test functions,
bounded by $C r^\omega\|\Phi\|_{\rm Lip}$ after both
scale sums. Indeed each translation is of size $O(r^\omega)$
in $u$ units and support is uniformly bounded. We get
$$
        \|A_{b,r}-\varphi_{R_0}*A_{b,r}\|_1
             \ll (R_0^{-\eta}+r^\omega)\|\Phi\|_{\rm Lip}.
$$
On the coarse mollification replace every translation $r u$
by zero at $L^1$ cost $O(R_0 r)$ using the bounded integrals
of $\Phi$. By positivity the resulting function is at most
$C_0$ times the translated mollification of
$\sigma_r*\sigma_r$, where
$$
      \sigma_r=\sum_{U\in\mathcal V(b),\ c_1r\le\ell_U\le c_2r}
                          \ell_U^s\delta_{x_U}.
$$
The [continuant renewal theorem](../2026-12-29-denominators/inversion.md)
implies that uniformly over all intervals $I$
$$
       \sigma_r(I)=\frac{a_b\log(c_2/c_1)}{B(b)}\kappa_b(I)
                         +O(r^{c_3}) .
$$
Indeed apply it at time $\log(1/r)$ to the first
$\lfloor c_4\log(1/r)\rfloor$ digits with $c_4>0$ small,
and use the cylinder interval estimate at the two endpoints
for the truncation. All words in the band are long enough.
After smoothing the cost of these replacements is
$O(R_0 r^{c_3})$ in $L^1$ by integration by parts.
Replacing the mollified density $g_b$ by itself costs a
negative power of $R_0$ by (3). Choose $\epsilon<\min(1,c_3)$
and then $\nu<\min(\epsilon\eta,\omega)$.
This proves (5).
