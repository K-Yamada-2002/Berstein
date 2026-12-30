# Two ranges of the Assouad spectrum of a marked fiber

Let $J=[4.1,4.52]$. Use the [marked fibers and neighborhoods](../2026-12-30-local-tests/slices.md).
In particular $F_t=D_t(0)$ in the notation of
[the covering bounds](cover.md#marked-heights). For $t\in M$ the
fiber is nonempty by taking a limit of shifts centered at sites
approaching the supremum. A neighborhood $\mathcal O$ fixes any
finite digits on both sides of 0 and the central digit in a witness.
The strict fiber requires a positive gap to the supremum over
noncentral sites. Write $F_t^{(2)}$ for its subset in which both
arms are eventually on digits 1 and 2.

Write $N_r$ for covering by maximum-norm balls of radius $r$. Use
the convention $r=R^{1/\theta}$, $0<\theta<1$, for the Assouad
spectrum $\dim_A^\theta$. This is the infimum of exponents giving
an upper bound $C(R/r)^{\text{exponent}}$ inside **all** balls of
radius $R$ centered on the set, for all sufficiently small $R$.
The Assouad dimension uses all $0<r<R$.

There are constants $0<\theta_-<\theta_+<1,\ \eta>0$, and a set
$Z\subset J$ with $\dim_H Z<1$, such that the following hold.

* At **every** $t\in J\cap M$,
  $$
       \dim_A^\theta F_t\le d(t)-\eta/2
                      \qquad(0<\theta\le\theta_-).              \tag{21}
  $$
  At **every rational** $t\in J\cap M$, $\dim_A F_t\le d(t)-\eta$.
* For $t\in (J\cap M)\setminus Z$, simultaneously for every
  neighborhood $\mathcal O$ and every
  $F_t^{(2)}(\mathcal O)\subset E\subset F_t$,
  $$
             \dim_A^\theta E=\dim_A E=d(t)
                       \qquad(\theta_+\le\theta<1).             \tag{22}
  $$
  In fact, for every sufficiently small $R$ there is a single
  $p_R\in F_t^{(2)}(\mathcal O)$ such that
  $$
    N_r\big(F_t^{(2)}(\mathcal O)\cap B(p_R,R)\big)
               \gg (R/r)^{d(t)}\qquad(R^{1/\theta_+}\le r\le R).
                                                                    \tag{23}
  $$
  The scale threshold and implicit constant may depend on the
  neighborhood and on $t$. The three exponents are uniform.

The same statements hold for either arm projection. The exact
exponent and a **fixed range** for (23) strengthen the
[earlier estimates with a tolerance](../2026-12-29-zooms/levels.md).
The exponent in (23) uses the full $d(t)$ even when both tails
must become binary. There is no uniform bound on the start of
those tails.

## Upper estimates

In all cases for every $0<r<R\le1$,
$$
                   N_r(F_t\cap B(p,R))\ll(R/r)^{d(t)}.          \tag{24}
$$
Indeed at first stop of one arm at $\ell_P\le R$ only boundedly
many cylinders meet the ball. Stop their suffixes at $r/R$.
The [uniform word bound (1)](../2026-12-28-absolutely/words.md#2-uniform-pressure-for-the-larger-family)
gives at most $C(R/r)^{d(t)}$ suffixes per cylinder. At fixed
central digit the second coordinate is the first reflected and
translated. There are boundedly many central digits. Use
[(16)](cover.md#marked-heights) with $e=0$ for rational $t$ and
for the global estimate $N_r F_t\ll r^{-d(t)+\eta}$. Take
$0<\theta_-\le\eta/2$. Since $d(t)\le1$,
$d(t)-\eta\le(1-\theta)(d(t)-\eta/2)$ in (21), proving it.
For the projections use the same arguments directly on one arm.

## Using a single binary system

First obtain a strict eventually binary witness in each prescribed
neighborhood outside one exceptional set of dimension below 1.
This uses [the localized restart](../2026-12-30-local-tests/slices.md#local-compact-sets)
with the **single** choice of all binary words of one sufficiently
large even length, and some fixed $1/2<D<\dim_H E_2$. Here $E_2$
is the full binary CF set and we use the
[binary block weights](../2026-12-28-slices/binary.md#prescribe-both-tails-outside-a-finite-word).
Only existence is needed, so the fixed-tolerance result suffices.
The restart gives the same dimension bound over the countably
many neighborhoods. Group the symbols as in
[the derivative selection lemma](../2026-12-29-zooms/stops.md#setting).
The attractor $K$ remains all of $E_2$.

In such a witness take outward prefixes $P,Q$ reaching past
the last digits different from 1 and 2. Make them long enough
that for arbitrary further digits in $1,\ldots,4$ every old
noncentral 3 or 4 has height uniformly below $t$. There are only
finitely many such sites and changing both distant tails has
uniformly small effect. Digits 1 and 2 are always below $4$.
The prefixes contain the prescribed neighborhood. They can have
opposite parities with $\ell_P,\ell_Q$ comparable by absolute
constants, by first stopping at the same sufficiently small
scale and then adding one digit if necessary.

Thus $t$ is in $a_0+F_P K+F_Q K$. Translate and divide this
output by a scale $\rho=\ell_P$ so the summands are $f,g$ with
opposite derivative signs, absolute derivative uniformly bounded
above and below and second derivative uniformly bounded. Denote
the normalized height by $T$. The following calculation applies
to every such pair of maps. Its exceptional dimension bound is
uniform. Take the union after undoing the normalization over
all these **countably many** prefix pairs and center digits.

## Requiring copies beyond the binary set

Use [the copy argument](../2026-12-29-zooms/copies.md), with
its scales
$$
        h=2^{-n},\quad \epsilon=h^b,\quad l=h\epsilon^2,\quad
        H=h\epsilon .
$$
Here $b>0$ is fixed and small. Use selected binary words $w,v$
and the common periodic block $u$ there. Write
$A_1=f F_w F_u,\ A_2=g F_v F_u$. Their absolute derivatives
are comparable to $H$ and their second derivatives are $O(H)$.
On the window $J_{wv}$ of radius $l$ we have, on $[0,1]$,
$$
       \sup |A_1+A_2-T|+\sup |A_1'+A_2'|\ll l .
$$

Change the test as follows. For a small fixed $\gamma>0$ put
$\zeta=\epsilon^\gamma$. Test **all** words $B$ over $1,\ldots,4$
with $c_4\zeta\le\ell_B\le\zeta$, taking $c_4$ from
[(19)](variation.md#a-supply-of-safe-words-at-any-small-scale).
Require
$$
                 T\in A_1(F_B K)+A_2(F_B K)                    \tag{25}
$$
for all these $B$ with the same $w,v,u$. No admissibility
condition is imposed at this stage. There are $O(\zeta^{-1})$
tests by disjoint interiors for incomparable words and bounded
multiplicity along each branch, since the scale drops at least
by half in two digits.

Here are the details verifying the change to the argument.
Each $A_i F_B$ has absolute derivative comparable to $H\zeta$
and second derivative $O(H\zeta)$. The sum of the two at a
common input still differs from $T$ by $O(l)$, with derivative
$O(l\zeta)$. With $\delta=l/(H\zeta)$ the map
$$
          (A_2 F_B)^{-1}(T-A_1 F_B(\cdot))
$$
is therefore $O(\delta)$ from the identity in $C^1$ on a fixed
closed interval containing $K$ in its interior in $(0,1)$.
Indeed the value estimate follows by the derivative bound and
the margin to the endpoints, then the derivative estimate by
the chain rule. Apply (1) of the copy argument **to the binary
tails after** $B$. Each failed test has complementary intervals
in $J_{wv}$ of length $O(l\delta^\kappa)$. After division by
$H\zeta$ both maps meet the uniform assumptions of (2) there.
Thus for $s_0<s<1$, summing over all tests, the bad part of
$J_{wv}$ has a cover of $s$-cost
$$
           \ll l^s\epsilon^{(1-\gamma)\kappa(s-s_0)-\gamma}.
$$
This is exactly the estimate (4) of that argument, with
$\gamma$ playing the role of its small stopping exponent.
First fix $\gamma$ small, then $s$ close enough to 1 for the
same strict summability inequality.

The [weighted cover argument](../2026-12-29-zooms/copies.md#passing-to-a-typical-exact-height)
uses only this estimate on $J_{wv}$, and the smoothed derivative
selection law for the **outer binary words**. Consequently, outside
a set of dimension strictly below 1 among points with positive
lower dyadic density, for every sufficiently large $n$ there is
a selected pair satisfying (25). By
[the whole-image argument](../2026-12-29-zooms/copies.md#the-whole-image)
the normalized image $f(K)+g(K)$ outside that density set itself
has dimension strictly below 1. Both bounds are uniform, since
all normalized derivative constants and the system are fixed.
The new words $B$ need not be binary. They do not enter the
density computation.

## Keeping safe tests

For each successful $n$ retain only the prefix-free family
from (19) at scale $\zeta$, ceiling $a=t-\zeta$ and alphabet
of size 4. For large $n$, $a>4$. Its size is at least
$$
            c\zeta^{-d(t-\zeta)}\gg\zeta^{-d(t)}
$$
by [(17)](variation.md). Choose one pair from (25) for each
retained $B$. On undoing the normalization each has central
height exactly $t$. The sites of the two copies of $B$ have
heights at most $a$ since **all** four-digit exteriors were
allowed in (19). Noncentral sites in $P,Q$ meet their earlier
bounds. All remaining digits are 1 and 2. Thus these points
belong to $F_t^{(2)}(\mathcal O)$, including the strict gap
condition for each individual point.

All pairs are in one ball centered on one of them with radius
$C\rho H$. In the first arm their $B$-cylinders have disjoint
interiors and lengths comparable to $r_0=\rho H\zeta$.
Every ball of radius $r_0$ meets boundedly many, so at least
$c\zeta^{-d(t)}$ such balls are required. For $r_0\le r\le C\rho H$,
a radius-$r$ ball can account for at most $C'(r/r_0)^{d(t)}$
of the radius-$r_0$ covering number by (24). Thus the lower
bound at radius $r$ is $\gg(\rho H/r)^{d(t)}$ in this **same**
ball. Both coordinates give the same estimate.

Now take the first $n$ with $C\rho H\le R$. For all sufficiently
small $R$ this $n$ is successful and $C\rho H\asymp R$. Fix
$$
              0<1/\theta_+-1<b\gamma/(1+b).
$$
Then $r_0\le R^{1/\theta_+}$ for all sufficiently small $R$.
For $C\rho H<r\le R$ a single point suffices for the estimate.
This proves (23), hence (22).

## A restriction along very good rational approximations

For every fixed $0<\theta<1$, at a Liouville height $t\in J\cap M$
there are arbitrarily small $R$ such that **every** radius-$R$
ball satisfies
$$
        N_r(F_t\cap B)\ll (R/r)^{d(t)-\eta/2},
                 \qquad r=R^{1/\theta}.
$$
Indeed if $|t-p/q|\le r$, use $F_t\subset D_{p/q}(r)$ and
(16), changing $d(p/q)$ to $d(t)$ at bounded cost by (17).
One can take the rational approximations in $J$, since its
endpoints are rational. Given $q$ take $r=q^{-N}$ with
$N(1-\theta)\eta/2>\alpha$ and infinitely many approximations
to this accuracy. This excludes (23) there. It does not
bound the limsup defining the spectrum at such an irrational
height for $\theta>\theta_-$.
