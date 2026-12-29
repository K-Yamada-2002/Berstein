# Square denominators and the size of the common list

Use the [projection estimate](projection.md) with its
[improved parameter when $d<1/2$](induction.md). We keep the return
matrices, noncentral restrictions and infinite constructions from
the preceding proofs. Only the counts of different integers are
changed here. In particular a statement about many integers in a
window need not hold at any particular integer.

## Near three rational heights

Let $q=41/10,43/10$ or $31/7$. Let $d$ be the dimension of the
stream graph specified in
[the original calculation](../2026-12-29-transpose/count.md#return-graphs).
For the first two heights this is the dimension of the full set
of central maxima and for the third we use only the 624-state
graph there. Fix $\nu>0$, a sign and $R>0$ small. Put
$$
 \kappa=d,\qquad T=\sqrt{\lambda/R},\qquad
 \lambda=\begin{cases}
             1/105 & (q=41/10,43/10),\\
             2/7   & (q=31/7).
          \end{cases}
$$
Then for some $\beta>0$ and all sufficiently small $R$ we get
$$
 \begin{aligned}
          r_m&=q\pm\lambda/m^2,\qquad
          |r_m-(q\pm R)|\le R^{1+\beta},\\
          \#\{m\}&\gg R^{-d/(1+\kappa)+\nu},\\
          |r_m-r_{m'}|&\gg R^{1+\kappa/(1+\kappa)}
                                               \quad(m\ne m'). \tag{5}
 \end{aligned}
$$
The same sign occurs twice. The denominator of $r_m$ in lowest
terms is comparable to $1/R$. For each $m$ a compact set $K_m$
has
$$
    r_m+K_m-K_m\subset S\cap L_3\cap M_3,\qquad
    \dim_H K_m\gg 1/\log(1/R).
$$
Here $S$ is the support of the variation of arm dimension.
At $31/7$ we can require $\dim_H K_m>3/500$.
The different elements of $K_m$ also give different marked
representations of $r_m$.

Use $H_0=1$ in [the count of paths](../2026-12-29-transpose/count.md#counting-on-small-windows),
where $W$ ranges over even loops with
$$
           m=(0,1)[L][W][E]\,(a,b)^{\mathsf T}/n,
           \qquad |m/T-1|\le T^{-\sigma}.
$$
Here $L,E,a,b,n$ are from that calculation. The loops have
$q_W\asymp T$, and there are $\gg T^{2d-\sigma}$ of them
for every sufficiently small fixed $\sigma>0$. Use the paired
graph or use this collection inside the full graph. The
established integer congruences and the left and right tests are
unchanged. At $31/7$ first discard all integers with fewer than
$c_0T^{2d-1}$ retained paths, as in
[the multiplicity argument](../2026-12-29-transpose/count.md#multiplicity).
There are $O(T^{1-\sigma})$ candidate integers so we can keep
at least half of the paths by choosing $c_0$ small.

Choose the $\xi$ of (1) smaller than $\nu$, then $\sigma$
below the corresponding $\sigma_0$ as well as the renewal
cutoff. In (1) use $r=c_L/d_L$, $G=T$ and
$v=[E]\,(a,b)^{\mathsf T}$. Multiply the output by $d_L/n$,
a fixed positive factor from a finite list. We obtain
$\gg T^{z(d)-\xi}$ different integers separated by
$\gg T^{(1-\kappa)/(1+\kappa)}$. The mean value theorem, using
a derivative of order $T^{-3}$ in absolute value, gives (5)
after taking $\beta<\sigma/2$. The conclusions for each individual
integer use the same
[block identity](../2026-12-29-transpose/fold.md#using-a-common-difference)
and [height checks](../2026-12-29-transpose/guards.md). No
word from another class is used in its identity.

At the first two base points one can instead require the
representations to be within $O(R^\theta)$ of any one prescribed
central pair, for fixed $0<\theta<1$. As in the earlier proof
use $H_0=R^\theta$. Now $G=T\sqrt{H_0}\asymp T^{1-\theta}$,
$d_L\asymp T/G$, and (1) is uniform in $c_L/d_L$. Then one gets
$$
 \begin{aligned}
 \#\{m\} &\gg G^{z(d)-\xi},\\
 |r_m-r_{m'}| &\gg R G^{-2\kappa/(1+\kappa)},\qquad
 |r_m-(q\pm R)|\ll R G^{-\sigma}.
 \end{aligned}
$$
In the count alone one should use the better of this estimate
and the earlier $G^{2d-\sigma}/(1+T H_0)^d$.
In particular the earlier count for $\theta=1/2$ is stronger.
The list selected for mutual separation may be smaller.

## Translation contacts

Use the graph of the
[common denominator list](../2026-12-29-rational-contacts/scales.md)
with dimension $d>1/2$. For every $\nu>0$, with some $\sigma>0$,
each sufficiently large $T$ admits a set of integers
$\mathcal M_T$ with
$$
 \begin{aligned}
       |m/T-1|&\le T^{-\sigma},&
       \#\mathcal M_T &\gg T^{2d/(1+d)-\nu},\\
       |m-m'|&\gg T^{(1-d)/(1+d)}
                    &&(m\ne m'),\\
       \dim_H\{x\in K_o:x\pm 1/m^2\in K_o\}
                         &>(2d-1)/4-\nu . &&
 \end{aligned}                                                \tag{6}
$$
The dimension holds for each sign. Use exactly the paths for
the common list with $m=c_W+2d_W$. Keep only classes of size
$\ge c_0T^{2d-1}$ as there, and apply (1) with $G=T$, $r=0$,
$v=(1,2)^{\mathsf T}$ to the remaining paths. Take the exponents
in the same order as in (5). Both the multiplicity threshold and
the admissibility of the returned words are unchanged.

The [approximation of projective contacts](../2026-12-29-rational-contacts/jets.md)
therefore holds with this larger common list. The small exponents
in that proof can be chosen after $\sigma$, which can first be
decreased. In particular every individual contact gets
$\gg m^{2d-\nu}$ projectivities with the specified determinant and
positive-dimensional intersection **for each** $m$ in this list.
The number of projectivities may be summed over $m$ since the
absolute determinants of the primitive matrices are different.
The list does not depend on the contact.

## Across the whole target

For $d(t)$ the one-arm dimension of the height sublevel, put
$d_N(t)=\dim_H\{x:\lambda(x),\lambda(Nx)\le t\}$ using Lagrange
constants. For $4.082<t<4.52173$, and any fixed $\nu>0$, there
is $\sigma>0$ such that for all sufficiently large $T$ we have
$$
 \begin{aligned}
   \#\{m: |m/T-1|\le T^{-\sigma},\
        d_{m^4}(t)>(2d(t)-1)/4-\nu\}
             &\gg T^{2d(t)/(1+d(t))-\nu}.                    \tag{7}
 \end{aligned}
$$
The selected integers can be required to have mutual distance
$\gg T^{(1-d(t))/(1+d(t))}$. This holds uniformly on compact
subintervals, including $[4.1,4.52]$.

Use the [uniform finite choices](../2026-12-29-transpose/multipliers.md#the-transpose-choice)
with dimension $1/2<d_*\le d(t)$ within $\nu/8$ of $d(t)$.
For each such choice apply the argument for (6) to the list
of padded paths there, with the actual reversal and height
check in that construction. The loop labels are distinct
and of fixed length, so expansion to single digits satisfies
the multiplicity hypothesis. The derivative of $2x/(1+x)$
is bounded by 2 and $(1-x)/(1+x)$ is decreasing. Thus one
may use $\xi<\nu/2$ in (1) and retain the exponents claimed
in (7), taking the smallest window exponent among finitely
many choices. The original proof takes the dimension bound
from the number of paths in a single class and uses unimodular
equivalence to pass to $d_{m^4}(t)$. Both steps are unchanged.
