# Prefixes giving both signs, before the last two tails are chosen

Use [the notation for a finite family](families.md) and fix
$\sigma=\pm1$. Let $D>0$ be its dimension. We construct a
family $\mathcal F_r^+$ of marked prefixes $(U,a_0,V)$
such that $\ell_U,\ell_V\asymp r$, $|\mathcal F_r^+|\ll r^{-D}$
and the common safety bound $c<q$ holds at all noncentral
positions of the finite word with any four-digit exteriors.
Write
$$
 G_{UV}(x,z)=\sigma( a_0+F_U(x)+F_V(z)-q)/r-1 .
$$
These functions are uniformly bounded on $[0,1]^2$.
They are sums of two functions with bounded second derivatives
and absolute first derivatives bounded above and away from zero.
There is $\alpha_*>0$ for which, for every fixed $B>0$,
every $1/2\le1+y\le3$, **each** $x,z\in[0,1]$, and
$r^{\alpha_*}\le\theta=o(1)$,
$$
        \#\{(U,a_0,V)\in\mathcal F_r^+:
                    |G_{UV}(x,z)-y|\le B\theta\}
                          \gg_B\theta r^{-D}.                   \tag{3}
$$
This estimate counts paths uniformly in the two prescribed
tail arguments. The remaining free tails are used later.

## 1. The expanding map

Use even block lengths, replacing symbols by pairs as in the
definition. The first-level intervals $A_i(J_4)$ are disjoint
in the interior of $J_4$. Indeed the one-digit images are
separated and already $F_a(J_4)$ is strictly above the lower
endpoint for every $a$. Thus two digits give strict interior
inclusion. On the union of first-level intervals take the map
$\mathscr T$ equal to $A_i^{-1}$ on each. Its image on each
piece is the whole $J_4$, it is analytic and uniformly
expanding, and the transition matrix is full. Its positive
$C^1$ roof is $\log|\mathscr T'|$. Its zero of pressure is $D$
by bounded distortion and separated cylinders. In particular
the two-sided Gibbs probability of a cylinder of code $W$
is comparable to $\ell_{u_W}^D$.

The reversed $u_i$ of any two distinct symbols have disjoint
cylinders since the words have the same length. Periodic
backwards repetitions of each give different reversed infinite
values $p_1,p_2$. Both itineraries land over any given
survivor interval. For a past word $v$ the temporal difference
is $2\log((1+p_v x)/(1+p_v x'))$, $p_v=F_{v^{\rm rev}}(0)$.
Thus the difference between the two limiting temporal
differences has derivative $2(p_1-p_2)/((1+p_1x)(1+p_2x))$
in $x$, everywhere nonzero in local coordinates. This
checks non-local integrability as in
[Naud, Definition 2.1 and Theorem 2.3](https://numdam.org/item/10.1016/j.ansens.2004.11.002.pdf#page=6).
The [short logarithmic counting theorem, Section 2](../../theory/verified/short-window-410.md#2-high-frequency-transfer-and-a-uniform-short-logarithmic-counting-window)
therefore applies. More explicitly, the proof of the
resolvent strip there needs just the expanding primitive
Markov map with these hypotheses, the elementary uniform
derivative estimates of the inverse branches and a fixed
initial prefix. Sum over starting intervals and both length
parities. For a terminal survivor $t_*$, the number of finite
codes $V'$ with
$$
    \big|-\log|(F_{U_0} A_{V'})'(t_*)|-L\big|<h
$$
is $\asymp h e^{DL}$ uniformly for $L$ large and
$e^{-\beta L}\le h\le1/2$, for some $\beta>0$. Here $A_{V'}$
means $F_{u_{V'}}$. Empty entry prefixes are allowed. We
only use the lower bound.

## 2. Selection by the last symbols

Take $G_W=F_{U_0} A_W$ and $H_W=F_{V_0} B_W$ for a common
finite code $W$. The entrance conjugacy gives
$G_W(t)+H_W(T(t))=q-a_0$ as a projective identity
where finite. Differentiating at a fixed infinite-code
point proves $\ell_{U_0 u_W}\asymp\ell_{V_0 v_W}$, since
$T$ there is regular with nonzero derivative.

Take distinct symbols $i,j$ and choose a sufficiently large
fixed $m$. Then
$$
          X=A_i^m F_P(x),\qquad Y=T^{-1} B_j^m F_Q(z)
$$
are in $J_4$, in disjoint fixed intervals, for all
$x,z\in[0,1]$. Indeed the latter expression converges
uniformly to the attracting point for $A_j$ by regularity
of $T^{-1}$ at the corresponding $B_j$ point. The first
converges to the attracting point for $A_i$. They lie
in the interior of $J_4$ by the two-letter inclusion.
Now use the outward words
$$
            U=U_0 u_W (u_i)^m P,\qquad
            V=V_0 v_W (v_j)^m Q .
$$
The centered difference from $q$ is exactly
$$
 G_W(X)-G_W(Y)
    =(-1)^{|U_0|}\ell_{U_0u_W}\Psi(p_{U_0u_W}),\qquad
 \Psi(p)=\frac{X-Y}{(1+pX)(1+pY)}.                             \tag{4}
$$
The order of $i,j$ can enforce either sign independently
of $W$ because the block lengths are even. In the chosen
order $|\Psi|$ is bounded above and away from zero with
bounded derivative for $0\le p\le1$.

Take all $W$ with $\ell_{U_0u_W}$ in a fixed band
$[c_1 r,C_1 r]$ large enough to contain
$[\tfrac12 r(1+y)/|\Psi(p)|,2r(1+y)/|\Psi(p)|]$ for all
arguments in (3). This choice of prefixes is independent
of $y,\theta,x,z$. Every conclusion before (3) now follows
from the fixed costs of the endings, the derivative bounds
and the Gibbs estimate. There are boundedly many lengths
along each path in this fixed band by exponential decay.
Different $W$ give different left words because the symbol
lengths are fixed.

## 3. Freezing a reverse suffix

Write $W=V'Z$, taking the shortest suffix in whole
symbols with $\ell_{u_Z}\le c_2\theta$ for a fixed small
$c_2>0$. Its scale is comparable to $\theta$. For the
full shift, the suffix cylinders partition the past
of any state. The two-sided Gibbs estimate gives
$\sum_Z\ell_{u_Z}^D\asymp1$. Fix a survivor $z_0$ and
use $t_*=A_Z(z_0)$. Reversing the digits and differentiating
the prefix give
$$
 \begin{aligned}
 |p_{U_0u_W}-p_{u_Z}|&\le\ell_{u_Z},\\
 \left|\log\ell_{U_0u_W}
    -\log\big(\ell_{u_Z}|(F_{U_0}A_{V'})'(t_*)|\big)\right|
                      &\le2\ell_{u_Z}.
 \end{aligned}
$$
The second identity before taking an error uses $A_Z(0)$
in place of $t_*$. Apply Section 1 with
$$
     L=\log\frac{\ell_{u_Z}|\Psi(p_{u_Z})|}{r(1+y)},
                 \qquad h=c_3\theta.
$$
Choose $c_3$ small in terms of $B$, and then $c_2$
sufficiently small. The two estimates and (4) then put
every counted word in the fixed band with the required
error in (3). Since $L=\log(\theta/r)+O(1)$ we can take
any fixed $0<\alpha_*<\beta/(1+\beta)$. This ensures
$e^{-\beta L}=o(\theta)$. The count for each suffix is
$\gg_B\theta(\ell_{u_Z}/r)^D$. Summing gives (3), with
no double count by the shortest suffix rule. The proof
works also for $\theta$ up to a sufficiently small
constant, with uniform lower bounds by the same estimates.
