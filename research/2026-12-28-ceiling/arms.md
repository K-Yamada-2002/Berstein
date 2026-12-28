# A formula with two independent tails and an exact indicator

Let $A\le t\le A+1$, $s=d(t)$. Use the one-sided law
$\kappa_t$ and constant $a_t$ from
[the open-word limit](../2026-12-28-periods/open.md#2-two-ends-of-arbitrarily-long-open-words),
identifying infinite tails with their fractional values.
Fix an arbitrary central word $O=U^{\rm rev}i V$, with the
marked digit $i$ at site zero. Use $x,z$ for the infinite
outward tails **after** $U,V$ respectively. Put
$$
     h=i+F_U(x)+F_V(z), \qquad
     Y=Y(x,z)=\cdots U^{\rm rev}i V\cdots
$$
with these two infinite exteriors. On the cylinder of $O$
the law in these coordinates is
$$
   \boxed{\quad
    d\omega_t=a_t\, h^{-2s}
       |F_U'(x) F_V'(z)|^s
       1_{\{Y\in X_t\}}\,d\kappa_t(x)\,d\kappa_t(z).\quad}       \tag{10}
$$
In particular for single-site heights use empty $U,V$ and
sum over $i$. The global indicator includes every noncentral
position and cannot simply be dropped.

## 1. The derivative weight

Use periods $OW$ with $|W|=n\to\infty$ and keep the cylinder
$O$ fixed. For the matrix $M_v$ of the fractional map $F_v$
with denominator $Q_v$, set $\rho_v=F_{v^{\rm rev}}(0)$,
$x_v=F_v(0)$. Then
$$
          M_W/Q_W=\binom{x_W}{1}(\rho_W,1)+O(\ell_W)
$$
entrywise, by determinant of absolute value one. For the
trace of $M_OM_W$ divided by $Q_W$ the main term is
$(\rho_W,1) M_O (x_W,1)^{\rm T}$. Its limit as the arguments
$\rho_W,x_W$ vary to $x,z$ is
$$
  (x,1) M_U^{\rm T} M_i M_V(z,1)^{\rm T}
    = Q_U(1+\rho_U x) Q_V(1+\rho_V z)
                     (i+F_U(x)+F_V(z)).
$$
Here the single digit matrices are symmetric. The positive
leading eigenvalue of $M_OM_W$ differs from its trace by
$O(1/Q_W)$ by the determinant and positivity. Its negative
$2s$ power is the periodic weight by evaluating the derivative
at the periodic fixed point. Thus the ratio to $\ell_W^s$
converges uniformly to the continuous weight displayed in
(10) without $a_t$ or the indicator. More precisely plug
$x=\rho_W,z=x_W$ there and the error tends uniformly to zero.
The weight ratio is bounded above by $\ell_O^s$ even before
taking limits by submultiplicativity.

## 2. Passing the constraints to the limit

Every genuine period here has $W\in\mathcal V_n(t)$.
Start with this latter family at weight $\ell_W^s$. By the
open-word theorem its two ends converge jointly to
$a_t\kappa_t\otimes\kappa_t$ on every finite set of coordinates.
In particular the same weak limit holds using the full tails
obtained by cyclic completion at the two ends. For any fixed
number $l$ of sites next to the marked block on either side,
test all these sites and the whole marked block. The boundary
of this finite family of tests has zero limiting measure.
Indeed at a fixed position, fix the arm on that side and vary
the opposite exterior tail. Its fractional contribution is
strictly monotone, and $\kappa_t$ has no atoms by the
cylinder bound. Thus weak convergence suffices also for
the indicators and any fixed cylinder test on the two tails.

For a remaining site in $W$ at distance $p\ge l$ digits
from the nearer end its minimum on $W$ differs from the
periodic height by at most $C2^{-p}$. If this height exceeds
$t$, its minimum is in $[t-C2^{-p},t]$. The weight of such
words is $O(2^{-ps})$ by the
[one-site interval estimate](../2026-12-28-absolutely/words.md#3-concentration-and-an-interface-test).
There are at most two sites per distance. Summing gives
$O(2^{-ls})$ uniformly in $n$. Consequently sending $n$ to
infinity and then $l$ to infinity gives (10) by the periodic
marginal convergence. This argument uses no non-atomicity of
the **maximum** over infinitely many sites.

The same tail bound applies directly in the limiting product
law. Indeed each finite prefix of an exterior is in
$\mathcal V(t)$ almost surely by factoriality. For a site
after $p$ letters, use its prefix through a further $p$
letters and its cylinder upper bound $C\ell_v^s$.
A violation again costs $O(2^{-ps})$ by that interval
estimate, even under arbitrary attachments on the inside.
This uniformity is useful when $|O|$ varies.

## 3. The one-sided law

For completeness put
$$
      Y_t^+=\{x:\text{every prefix of }x
                             \text{ belongs to }\mathcal V(t)\}.
$$
This is equivalently the set on which at each site the
minimum over the inward exterior on the free end, using
the actual infinite continuation on the other side, is at
most $t$. The two formulations agree by taking longer
prefixes. For any word $U$ and Borel set $E$ of one-sided
tails,
$$
    \kappa_t(F_U E)=\int_E |F_U'(x)|^s
                 1_{\{F_U x\in Y_t^+\}}\,d\kappa_t(x).          \tag{11}
$$
Indeed in the open sum over $Uv$ factor off
$|F_U'(x_v)|^s$ from the weight, retaining $v\in\mathcal V_n(t)$
and testing the new minimum conditions on $Uv$. For the
first bounded number of positions use convergence at the
one end, since each limiting equality has zero mass. For
a site after $p$ digits of $v$, adding $U$ can increase
the old minimum by at most $C2^{-p}$, so even if the site
is near the far end, use the $p$ digits on the side of
the attachment in the one-site concentration bound.
The total error beyond distance $l$ is $O(2^{-ls})$.
Test first with cylinder sets $E$ and cancel the common
constant $a_t$. Uniqueness of extension proves (11).

## 4. A quantitative change of the two end laws

For $A\le t\le u\le A+1$, $w=u-t$ small and fixed $K>0$,
$$
 |a_t-a_u|+\|\kappa_t^{(m)}-\kappa_u^{(m)}\|_{\rm TV}
             \ll_K w^{d(u)}\log(e/w)
       \quad(0\le m\le K\log(e/w)).                            \tag{12}
$$
Here superscript $(m)$ denotes the first $m$ letters.
Take an open word of length $n=\lceil C_K\log(e/w)\rceil$
large enough to make the endpoint error in the open-word
theorem $O(w^2)$, and to give at least $1+\log_2(1/w)$
letters on the longer side of every site. In the common
words the exponent change has total cost $O(n w^{d(u)})$
by the dimension increment bound and the uniform length
sums. Each added word at $u$ has at least one site whose
minimum lies in $(t,u]$. Use the one-site bound at $u$ on
the longer side, then sum the $n$ possible sites.
This bounds the difference of the finite measures by
$O(n w^{d(u)})$. Taking masses and normalized marginals
gives (12) since $a_t,a_u\ge1$. A total variation estimate
for the two laws on **infinite** digit sequences is not
needed or inferred.
