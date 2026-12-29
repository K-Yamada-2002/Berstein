
# How common is the quadratic displacement?

Use [the two-ended estimate](collar.md), and let $\mu$ be a
$\delta$-regular probability on $\Gamma$, for example normalized
Hausdorff measure. Put
$$
     d_u(p)=\operatorname{dist}(p,E(u)),\qquad
     \eta=u^{2\delta}.
$$
All estimates below are uniform for sufficiently small $u>0$.
There is $c_0>0$ such that for $0<r\le c_0 u^2$,
$$
 \begin{aligned}
  \mu\{d_u>r\}
       &\asymp \min\{1,\eta (1+\log(u^2/r))\},                \tag{4}\\
  c\, r^{C\eta}\ \le\ \mu\{d_u\le r\}
       &\le C\, r^{c\eta}.                                   \tag{5}
 \end{aligned}
$$
In particular, for any fixed $a>0$,
$$
          \int d_u^a\,d\mu\asymp_a u^{2a+2\delta}.                \tag{6}
$$
Every median of $d_u$ lies between $\exp(-C/\eta)$ and
$\exp(-c/\eta)$. The Hausdorff, lower box and upper box dimensions
of $E(u)$ are all $\delta-\Theta(\eta)$. The definition uses
**every** competitor relative to a fixed mark, whereas the earlier
[pressure estimates](../2026-12-28-double/loss.md) involve
asymptotic constraints.

## Where a competitor can be high

Partition $\Gamma$ by first-arm prefixes stopped at
$\ell\le V_j=2^{-j}$, $j\ge0$. At zero use the empty word.
Atoms have diameter at most $V_j$, separation at least $cV_j$
and probability comparable to $V_j^\delta$. This follows by the
first differing digit and regularity. These are nested partitions
even if a single digit crosses multiple thresholds.

Fix $K$ large and consider all points with some noncentral
$h_i>A-Ku$. Only a special 3 is possible. On each side of this 3
the actual fraction is within $Ku$ of its specified greedy maximum.
Both sides must agree with the respective greedy digit words
up to the first crossing of scale $K' u$ for fixed large $K'$.
A disagreement before completing that prefix separates the two
values by at least $c K'u$. In the inward direction the prefix
fits into the visible digits before the center by the strict
early difference in [the proof of (1)](collar.md).
Both forced scales are comparable to $u$.

On the arm containing the site, let $W$ be the part from the
center up to the beginning of the forced digits, excluding the
center and the forced digits. The arm must therefore start with
$$
                 W\,U_-^{\rm rev}\,3\,U_+ ,
$$
where $U_\pm$ are the forced words. Assign it to level $j$ by
$V_j/2<\ell_W\le V_j$. Then
$$
          L_i\asymp V_j u,\qquad
          \ell_{W U_-^{\rm rev}3U_+}\asymp V_j u^2 .           \tag{7}
$$
In each level-$j$ atom the number of choices of $W$ is bounded,
also when the site is on the second arm. The two arm distances on
$\Gamma$ are equal, and intervals of comparable prefix scale
meeting an interval of that size have bounded multiplicity.
Indeed incomparable words are separated on $J$, and nested words
in the scale range have bounded length difference. There are
only the four special edges with the choice of arm.

Consequently all the events at level $j$ are covered by a set $B_j$
of atoms at level $j+k$, with $k=\lceil\log_2(1/u^2)\rceil$,
such that for each level-$j$ atom $P$,
$$
                     \mu(B_j\cap P)\le C_1\eta\,\mu(P).       \tag{8}
$$
To see this, each particular forced prefix intersects only boundedly
many of those small atoms. Use the nested fine atoms inside each
$P$. This covers events at any site without a factor for the
number of possible positions.

## Upper tail and survival lower bound

To approximate $p\in\Gamma$ within $r$, perform the binary-loop
replacement in (1) at scale $D=c_1 r$ with a small enough constant.
If the resulting point is outside $E(u)$, there is a site with
height $>A-u$ before the loop cuts. From (1) we obtain
$$
                       c D/u\le L_i\le C u.
$$
The site occurs within the words kept from $p$ for $u$ small,
as the scales at and after the initial stop are $O(D)$.
The change at that site is $O(D/L_i)=O(u)$, by the common
preceding digits and bounded distortion. Hence $p$ belongs to
the event above with one fixed $K$. By (7) it is in some $B_j$
with $V_j\ge c' r/u^2$. Summing (8) yields the upper estimate
in (4).

For the lower estimate in (5), a point avoiding $B_j$ for all
these $j$ has $d_u\le r$. Let $a_m$ denote the probability of
avoiding all sets $B_j$ with $j+k\le m$, taking $a_0=1$.
For $m\ge k$ condition at $m-k$ to obtain
$$
                 a_{m-1}-a_m\le C_1\eta a_{m-k}.
$$
For fixed $C_2>2 C_1$ and small $u$, induction gives
$a_m\ge (1-C_2\eta)a_{m-1}$, since
$(1-C_2\eta)^{-(k-1)}\le2$. Taking $m=\lceil\log_2(1/r)\rceil+O(1)$
large enough proves the lower bound in (5).

## Reverse tail and survival upper bound

Work in any ball $B$ with center in $\Gamma$ and radius
$V\le1$. For each $j\ge0$ take a separated net inside its
concentric half-ball at scale $W_j=c_2 V 2^{-j}$ for a small
constant $c_2$. It has order $(V/W_j)^\delta$ points.
Apply the local reverse estimate after (2) at each of them
at radius $W_j/4$. This gives a union $H_j\subset B\cap\Gamma$
of separated balls on $\Gamma$ of radius $c_3 W_j u^2$ where
$d_u>c_3 W_j u^2$. Centers are still separated by at least
$W_j/2$, and $\mu(H_j)\asymp\eta\mu(B)$.

If $l>j$, a ball in this first union meets at most
$C(1+(W_j u^2/W_l)^\delta)$ balls from $H_l$, by regularity.
Hence
$$
 \mu(H_j\cap H_l)\ \le\
       C\mu(B)\left(\eta\,2^{-\delta(l-j)}+\eta^2\right).
$$
Cauchy–Schwarz on the sum of $m$ indicators now gives
$$
       \mu\left(\bigcup_{0\le j<m}H_j\right)
             \ \ge\ c\,\mu(B)\min\{1,m\eta\}.                 \tag{9}
$$
Use $V=1$ and all $j$ for which $c_3 W_j u^2\ge r$.
For $c_0$ sufficiently small this proves the other half of (4).
The moment estimate (6) follows by integration using
$d_u\ll u^2$ and the integrability of $x^{a-1}(1+|\log x|)$.

Taking $m=\lceil1/\eta\rceil$, (9) removes a fixed fraction
from every such ball at distance greater than $V\exp(-C_3/\eta)$.
Let $N(V)=\{p\in\Gamma:d_u(p)\le V\}$. A maximal $V$-separated
family in $E(u)$ gives disjoint radius-$V/4$ balls in $N(V)$
whose measures total at least a constant times $\mu(N(V))$,
by covering $N(V)$ with the corresponding radius-$2V$ balls.
Use (9) in those small balls. Thus for fixed $C_4,c_4>0$,
$$
       \mu(N(V\exp(-C_4/\eta)))\le(1-c_4)\mu(N(V)).
$$
Iteration proves the upper bound in (5). The median assertion
uses this estimate and the upper bound in (4).

## Size of the compact surviving set

A disjoint packing of $E(u)$ and (5) give
$\overline{\dim}_{\rm B} E(u)\le \delta-c\eta$. For the Hausdorff
lower bound use $E'=\Gamma\setminus\bigcup_{j\ge0} B_j\subseteq E(u)$.
Each removed set is clopen relative to $\Gamma$. In any finite
cover of $E'$ by partition atoms of levels at least 1, let $b_m$
be the sum of the measures of the covering atoms of level $m$.
Let $a_m$ now be the survival probability when these covering atoms
are also removed at their own levels. By compactness $a_m=0$
for all sufficiently large $m$. As above,
$$
            a_{m-1}-a_m\le b_m+C_1\eta a_{m-k}
$$
with $a_m=0$ for negative indices. For $\lambda=1+2 C_1\eta$ we
have $\lambda-1\ge C_1\eta\lambda^k$ when $u$ is small.
Multiplying by $\lambda^m$ and summing from 1 gives
$$
  \sum_{m\ge1}\lambda^m b_m
     \ge 1+(\lambda-1-C_1\eta\lambda^k)\sum_{m\ge0}\lambda^m a_m
     \ge1.
$$
Thus the covering cost at exponent $\delta-\log_2\lambda$
is bounded below. Indeed probabilities are $O(2^{-m\delta})$ and
an arbitrary small ball meets only a bounded number of atoms at
the comparable scale. Replacing balls by these open relative
atoms also justifies reducing to finite covers. This proves
the dimension claim.
