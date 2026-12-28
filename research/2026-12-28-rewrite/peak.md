# Proof of the unique worst height

Use $A=121322113212121213332$, $B=1311132122212223212=13B'$,
$z=(\sqrt5-1)/2$ and $\rho=z^2$. At the constant tails the
mark and the height at $+2$ on the $B$ side are
$$
 t_*=3+F_A(z)+F_B(z),\qquad c_*=3+F_{13A}(z)+F_{B'}(z).
$$
[optimum.py](optimum.py) verifies the two algebraic expressions in
the [theorem](README.md#theorem). We use the displacement formula
[(1)](constant.md#exclusion-of-other-representations), now with $d=1$.

## The compulsory central word

The same [outer interval test](constant.md#exclusion-of-other-representations)
is applied to the **whole** target interval $t_*\pm10^{-18}$ with
competitor bound $4.4279435174978094>c_*$. At radius 28 there
are just three pairs after ordering the arms, each starting with
$A1^6,B1^6$. The test uses no word exclusions. For comparison a
slightly lower competitor bound $4.4279435174978093$ eliminates
the entire closed interval
$$
 [4.51944896999223529887,\ 4.51944896999223529900]
$$
at radius 32. This separate finite exclusion is a consistency check.

For a tail $w$ starting with a digit other than 1 we have
$1/4\le w\le4/9$ in value. Write
$$
 L=-D(4/9),\qquad H=-D(1/4),\qquad E=\rho^6,\qquad
 l=\frac{L}{1+E/5},\quad h=\frac{H}{1-E/5}.
$$
Here $0<L<H<1/5$, and in fact $|D|\le1/5$ throughout $J$.
For the four heads $A,B,13A,B'$ the absolute value of $\omega$
is below 1. Thus if the first non-1 occurs after $p\ge6$ copies
of 1 following $A$, the change $\delta X$ from $F_A(z)$ has
sign $(-1)^p$ and magnitude in $c_A\rho^p[l,h]$. Likewise use
$q$ and $\delta Y$ on the other side.

Opposite signs require $q-p\le3$ or $q-p\ge5$. The exact tests
$$
 14c_Ah<13c_Bl\rho^3,\qquad 14c_Bh\rho^5<13c_Al
$$
give in the first case $14|\delta X|<13|\delta Y|$, and in the
second case $14|\delta Y|<13|\delta X|$. In particular, cancellation
is impossible except when neither arm ever departs. At $t_*$ the
constant tails are forced. All other positions except $+2$ have
height below $4.38$ by the [head and free-word estimates](constant.md#the-center-with-1s).
This proves $m(t_*)=c_*$ and the claimed uniqueness.

More generally, for $|t-t_*|\le10^{-18}$ any such pair satisfies
$$
 \max(|\delta X|,|\delta Y|)\le14|t-t_*|,
 \qquad t-t_*=\delta X+\delta Y.
$$
With the first two digits on the right fixed to 13, the competitor
is $3+F_{13}(X)+F_{13}^{-1}(Y)$ for the two arm values $X,Y$.
Here $F_{13}(x)=(3+x)/(4+x)$ is increasing with derivative below 1,
and its inverse has derivative at most $(4+4/5)^2<24$ on $F_{13}(J)$.
If the changes have opposite signs, the total change is bounded
in magnitude by the larger of the two changes in these functions.
If they have the same sign, their original absolute values sum to
$|t-t_*|$. In either case the new competitor is at least
$c_*-336|t-t_*|$. This also holds as a lower bound on the cost
of representations above the screening cap, so it bounds $m(t)$.

## Attaining a strict improvement away from the center

For the [even insertions](constant.md#the-center-with-1s) write
$t=t_*\pm\rho^n s$, where $n\ge6$ is even and $0<s<h_0$.
Here $h_0$ is the largest upper endpoint needed for the corresponding
side, taken from the first template. On the $B$ side, after the $n$
copies of 1 every template prescribes exactly $k$ further 1s followed
by a 2 or a 3. We have $k=3$ on the left and $k=5$ on the right.
Thus the $B'$ term of the competitor **decreases**. On the other
arm use the crude bound $|D|\le1/5$ without a departure assumption.
Formula (1) bounds the total decrease below by $\rho^n$ times
$$
 c_{B'}\rho^k\frac{L}{1+E/5}
 -\frac{c_{13A}}{5(1-E/5)}
 \ >\ 4h_0 .
$$
The strict inequality is checked in $\mathbb Q(\sqrt5)$ on each
side. Every other competitor is below $4.38<c_*-4|t-t_*|$.
This proves the desired upper bound on $m(t)$ all the way to the
two adjacent direct chains. Every target of the remaining chains
and insertions has a representation of cost strictly below $c_*$
by [the entry checks](README.md#direct-entries-and-gluing). This
finishes the proof of the global maximum and both local estimates.
