# Smoothing uniformly in the rational cutoff

Use the real-line measures of [one root](root.md), supported
in $[0,1]$. For each fixed smooth compactly supported $\psi$
of integral zero set $\psi_R(x)=R\psi(Rx)$. We prove, with
$\eta>0$ independent of $N\ge1$ and $4\le b\le4.39$,
$$
     \|\psi_R*\mu_{b,N}*\mu_{b,N}\|_1\ll_\psi R^{-\eta},
                       \qquad R=2^n\ge2.                       \tag{13}
$$
This is a version of [slope averaging](../2026-12-28-absolutely/smoothing.md)
in which the last tested digit depends on the prefix.
Write $s=d(b)$, $D_0=11/20$, $r=N^{-2}$, $\mu=\mu_{b,N}$,
$c_*=\lceil\log_2 25\rceil$ and $\beta=1/(10000c_*)$.

## 1. Scales and free tails

The density of $\mu$ has total variation $O(1/r)$ as a
function on the line. Indeed each component of $K_{b,N}$
of positive length contains an irrational with a tested
prefix $WB$ as in the [exit formula](exits.md). There are
$O(r^{-s})$ choices of $WB$ by the scale sums for $W$.
Within one such cylinder the surviving part is an interval,
up to endpoints. Each required digit test is monotone in the
remaining argument by the derivative estimate for $p_b$ in
[the root proof](root.md#1-a-flexible-version-of-the-exit-calculation).
The denominators through the stop are determined by the
prefix. Bounded $N$ can use the finite union of rational
holes directly. This proves the variation bound since the
density is $r^{s-1}$ where positive.
For $R>r^{-1-\beta/30}$ use cancellation and translation of
this density to get $O(1/(Rr))$, sufficient for (13).

For $R\le r^{-1-\beta/30}$ and large $n$ put
$$
 \delta=R^{-1+\beta},\quad \rho=R^{-2\beta/3},\quad
 T=R\delta\rho=R^{\beta/3},\quad Y=N\sqrt\delta,\quad
 m=\lfloor\beta n/(10c_*)\rfloor .
$$
Thus $r/(\delta\rho)\le R^{-3\beta/10}$,
$Y\to\infty$ and $\rho=T^{-2}$. Stop the first arm at the
first prefix $P$ of scale $\le\delta$, writing $x=F_P(z)$.
Then $\delta/25<\ell_P\le\delta$, $P\in\mathcal V(b)$ and
$n/(2c_*)\le |P|\le n+2$. These follow since the stop is
well inside the open part $W$ and from the scale bounds.
Stop $z$ at first scale $\le\rho$ with prefix $j$.
Write $a=F_P'(x_j)/\delta$, so $1/100\le|a|\le1$.

For the free test $G_{b,L}$ of [one root](root.md) use the
dominating measure
$$
           d\lambda_0(z)=Y^{2(1-s)}G_{b,Y/20}(z)\,dz .
$$
It has bounded mass and the uniform $s$ interval bound.
Every surviving suffix after $P$ passes this test.
Indeed the full denominator after $P v$ is
$Q_P Q_v(1+\rho_P x_v)$, so $Q_v\le Y/20$ is enough,
and the inward fraction at the new junction belongs to
the four-digit hull. In this measure the stop $j$ lies well
inside its own open word, with $|j|>2m$ and
$\rho/25<\ell_j\le\rho$. Only such open stops need be
considered. In particular
$\sum_P\ell_P^s+\sum_j\ell_j^s\ll1$ by the scale bounds.
The real change of variables on the first arm gives, on
this support, the factor
$$
       \ell_P^s (\ell_P/\delta)^{1-s}(1+\rho_P z)^{-2}
$$
in front of $\lambda_0$ times the remaining tests.

## 2. Removing the moving endpoint from the slope average

For each $P,j$ use these approximations, measured in total
mass after summation. Fix $0<\theta< D_0-1/2$.
Partition $[1/100,1]$ into $O(T^\theta)$ bins of width at most
$T^{-\theta}$, with representative $a_0$ for $|a|$.

* Replace $z$ by $x_j$ in the smooth factor, at cost $O(\rho)$.
  Test the sites of $P$ and first $m$ of $z$ with $j$ completed
  by twos. Their original tests are required since all of
  these sites are before the denominator stop. The change
  costs $O((n+4^{m+1})\rho^s)$. In fact for each $P$ a site
  of $P$ has at most one boundary in $z$ by strict monotonicity
  for the fixed digits. A site in the first $m$ digits has
  at most one for each fixed prefix through that digit.
  A switch requires $z$ within $\rho$ of one of these boundaries,
  since the completion retains $j$. Use the interval estimate
  for $\lambda_0$ and sum $\ell_P^s$. This leaves only a test
  depending on $P,j$.
* At the remaining sites of $z$, first keep their true
  denominator thresholds but replace the inward fraction by
  the free minimum over the four-digit hull at the junction
  after $P$. This weakens each test. A switch at a site
  following $k\ge m$ digits requires the free height within
  $C2^{-k}$ of $b$. The total cost is $O(2^{-s m})$.
  Here are details making it uniform even when $\log N$
  is arbitrarily large compared to $n$. For the prefix $v$
  through the preceding $k$ digits we need $Q_v\le Y$.
  Under $\lambda_0$, the sum of $\ell_v^s$ over such prefixes
  of a **fixed length** is bounded. Indeed dropping a fixed
  number of final letters puts the prefix inside the open
  word of the $Y/20$ test, by denominator growth every two
  digits and the three-letter buffer in the exit proof.
  The discarded letters are bounded, since after the first
  crossing of $Y/20$ each further multiplier up to $Q_v$
  is at most 20. Use the open length bound on the rest.
  On a specified $v$, the following digit is bounded on a
  switch, and the following fractional argument must lie
  in an interval of length $O(2^{-k})$ by the free test.
  The interval bound on the image under $F_v$ gives cost
  $O(\ell_v^s 2^{-s k})$. Sum in $v,k$ and then $P$.
  For the initial $m$ digits the free tests are redundant
  when the original tests hold.
* Replace the true threshold for all free suffix tests by
  $Q_v\le Y\sqrt{a_0}$. The resulting suffix law is exactly
  $Y^{2(1-s)}G_{b,Y\sqrt{a_0}}(z)\,dz$ before restriction to
  the stop $j$. For prefixes $v$ ending before $j$ the
  thresholds agree in their decisions since $Q_j\ll\rho^{-1/2}
  \ll Y$ with ratio tending to zero. For longer $v$ the
  true threshold divided by $Y$ is
  $\sqrt{\ell_P/\delta}/(1+\rho_P x_v)$, within $O(\rho)$
  of $\sqrt{|a|}$. For a fixed $z$ in $\lambda_0$ a switch
  can therefore occur only with
  $|Q_v/Y-\sqrt{|a|}|\le C T^{-\theta}$. There are boundedly
  many $v$ with $Q_v\asymp Y$ on this $z$. For each, the
  [finite slope estimate](../2026-12-28-absolutely/slopes.md)
  with $x_j$ fixed gives mass $O(T^{-\theta})$ in $P$ at
  each length. Sum the $O(n)$ lengths and integrate in $z$.
  This step costs $O(nT^{-\theta})$.

All these errors decrease by powers of $R$. They bound the
errors in (13) as well by the bounded mass of the second
arm. In particular the suffix distribution is now independent
of $P$ within a bin and a fixed $j$, apart from a bounded
scalar and the factor $\ell_P^s$.

## 3. Averaging

For each $j$ and bin take the law $P_1$ of $(z-x_j)/\rho$
under the last suffix measure restricted to $j$ and divided
by $\ell_j^s$. Stop the second arm at its first prefix $k$
of scale $\le\delta\rho$ and use the law $P_2$ of
$(y-x_k)/(\delta\rho)$ under $\mu$ restricted to $k$ and
divided by $\ell_k^s$. Again $k$ is well inside its open
word, so $\sum_k\ell_k^s\ll1$. Both laws have bounded mass,
bounded support and interval bound $C h^{D_0}$ by the
conditional estimate for one root. Linearize
$$
       F_P(z)=F_P(x_j)+F_P'(x_j)(z-x_j)+O(\delta\rho^2).
$$
The total $L^1$ cost is $O(R\delta\rho^2)=O(T^{-1})$ by
translation of the kernel, summing with the original bounded
masses. Translate and dilate separately inside the norm
for each triple $P,j,k$. Up to a bounded scalar and
$\ell_P^s\ell_j^s\ell_k^s$ the upper bound is
$$
            N(a)=\|\psi_T*(a\cdot)_*P_1*P_2\|_1 .
$$
It has Lipschitz constant $O(T)$ and
$\int_{-2}^2 N(a)\,da\ll T^{1/2-D_0}$ by
[the averaging estimate and its zero-integral extension](../2026-12-28-absolutely/smoothing.md#averaging-in-a-slope).
At fixed $j,k$, bin and length of $P$, the slopes give
weight $O(T^{-2})$ on intervals of length $T^{-2}$ by
the finite slope bound. Thus the weighted sum of $N(a)$
is $O(T^{1/2-D_0}+T^{-1})$, by comparing suprema with
averages on these intervals. Even allowing all bins and
lengths this costs $O(n T^\theta(T^{1/2-D_0}+T^{-1}))$.
This and the preceding errors prove (13).

## 4. Total variation for sums

Take a compactly supported smooth mollifier with integral 1.
Differences at successive dyadic scales have integral zero,
so telescoping (13) gives an $L^1$ error $O(R^{-\eta})$
for smoothing $\mu_{b,N}*\mu_{b,N}$ at scale $R$.
By (12) the same band bounds pass to
$D(b)^2\eta_b*\eta_b$ on taking weak limits. Its mollifications
therefore converge in $L^1$ to a density with the same
smoothing error. On the mollified expressions (12) gives
error $O(R N^{-c})$ in $L^1$, by integration by parts against
the difference of the cumulative masses and bounded support.
Taking $R$ a sufficiently small fixed power of $N$ yields
$$
   \|\mu_{b,N}*\mu_{b,N}-D(b)^2\eta_b*\eta_b\|_{\rm TV}
                                      \ll N^{-c'} .            \tag{14}
$$
The constants are uniform in $b$ and (14) holds also after
projection to the circle.
