# A pair of convergents suffices at every later order

Rank the [four gaps](../2026-12-28-largest/README.md) by decreasing
length. Work in a closed half of one gap, from its true endpoint
$\tau$ to the midpoint, and let $\epsilon=+1$ for a left endpoint
and $-1$ for a right endpoint. We write $Q_0$ for the starting
order in the table below. These are sufficient starting orders
for this choice of initial convergents.

|Endpoint|$Q_0$|First cut lengths on the two arms|
|---|---:|---|
|1L|15|5, 1|
|1R|8,578|10, 10|
|2L|9,248|11, 13|
|2R|1,156|10, 10|
|3L|3,813|11, 11|
|3R|3,965,353|20, 10|
|4L|13,327|11, 13|
|4R|8,578|10, 10|

The starting fractions and all step checks are in
[chain.json](chain.json). Use the explicit two arms at the endpoint
in the earlier proof, each a finite head followed by a repeating
word. Write $x_*,y_*$ for their fractions and $p_k/q_k$ for a
convergent after $k$ digits of either arm, including $0/1$ at
$k=0$. The denominator data of the two arms are kept separate.

Except in case 1L every period is a rotation of
$$
                W=\texttt{313121313111}.
$$
Index its digits by $0,\ldots,11$. At a cut at or beyond the
end of the head the phase $j$ is the index of the **next**
digit of $W$ in that rotation. Mark exactly the cuts of phases
$0,2,6$. These occur at successive distances $2,4,6$.
Start with the first marked cut at or after the end of each
head. This is the last column of the table, with $Q_0$ the
larger of the two denominators there.

For $Q\ge Q_0$ on each arm take the last marked cut with
$q_k\le Q$. For 1L always keep the two starting cuts.
Call the resulting two fractions $p/q,r/s$.

**Claim.** The part of this closed half passing the finite
test is exactly the closed interval from $\tau$ to
$$
          t_Q=\sqrt{B_\epsilon(3,p/q,r/s)}                       \tag{3}
$$
using [formula (2)](tree.md#the-exact-height-calculation).
For 1L this is a singleton. Otherwise the interval has positive
length. From $Q_0$ on its length drops strictly at each new marked
denominator on either arm and is constant in between.

## Getting to the first cut

By [start.py](start.py), every solution with $Q\ge Q_0$
in this half has central integer 3, and, up to exchanging arms,
satisfies the two comparisons
$$
        \epsilon(x-p_{k_0}/q_{k_0})\le0,\qquad
        \epsilon(y-p'_{k'_0}/q'_{k'_0})\le0,                     \tag{4}
$$
where $k_0,k'_0$ are the initial cuts. In detail, use the rational
enclosures of the endpoints and midpoint to enclose the half,
then round out again in units of $10^{-38}$. At this upper
height the holes are smallest. Lower bounds for both radii
are obtained by flooring the radicals or adding one unit to
the floor before subtraction, then rounding the radii down.
As in the [Farey tree](tree.md), split a rectangle at a mediant.
For its lower portion round the center up and subtract the
lower bound for $\beta$, for its upper portion round down and
add the lower bound for $\alpha$. Omit rectangles disjoint from
the sum constraint. The other stopping test requires (4)
throughout the rectangle in one orientation. All branches end
this way or by disjointness before any denominator $>Q_0$
would be needed. This small test uses no assertion about the
as yet unvisited descendants.

In 1L the two upper bounds are $11/15-\beta_{15}(t)$ and
$1-\beta_1(t)$. Formula (2) gives exactly $103037/71^2$
after squaring. This proves (3) by membership of the true endpoint.
In fact 15 is the first possible order. For $z=-217/142$
at the true height and all $q\le 15$, the only equality pairs
$(p,q)$ are $(-4,1),(11,15)$ and there are no violations.
This follows by direct substitution for $|p|\le 8q$, outside
which the test is strict. A small increase of $x=z+t/2$
with $y$ fixed keeps the first equality constraint satisfied
and makes the height strictly larger. This also follows from
the [finite tree](profile.json).

## The chain on one arm

Consider one of the other seven endpoints. Put
$$
 h_\sigma(q,t)=\frac{2}{t+\sqrt{t^2+4\sigma/q^2}},
 \qquad \sigma=\pm1.
$$
These are $q^2\beta_q(t)$ for $+1$ and $q^2\alpha_q(t)$ for $-1$.
They are positive, less than $.24$, and differ from $1/t$
by at most $1/q^2$, since $t h_\sigma=1-\sigma h_\sigma^2/q^2$.
For the first arm set
$$
 \begin{aligned}
 \sigma_k&=(-1)^{k+1}=\operatorname{sgn}(p_k/q_k-x_*),\\
 g_k&=q_k^2|p_k/q_k-x_*|,\\
 c_k(t)&=g_k-h_{\sigma_k}(q_k,t),\qquad
 f_k(t)=g_k+h_{-\sigma_k}(q_k,t).
 \end{aligned}
$$
Use the same notation on the second arm. Along the direction
$\sigma_k$ from $x_*$ the open hole of this convergent is between
$c_k(t)/q_k^2$ and $f_k(t)/q_k^2$.

Here are the precise inequalities checked by [chain.py](chain.py).
All estimates from $k_0$ on hold for every $t\in[4.52103,4.52174]$.

1. At and after the first cut, $c_k(t)>0$, $f_k(t)>.4$.
   All marked cuts have $\sigma_k=\epsilon$ and $c_k(t)<.01$.
2. For successive marked cuts $k,l$,
   $$
            c_l(t)<c_k(t)(q_l/q_k)^2<.22.                       \tag{5}
   $$
   For $k<i<l$ with $\sigma_i=\epsilon$,
   $c_k(t)(q_i/q_k)^2<c_i(t)$.
3. For $0\le i<k_0$ and $|t-\tau|\le10^{-6}$ we have
   $c_i(t)>0$. When $\sigma_i=\epsilon$ we have the stronger
   $c_i(t)>.01(q_i/q_{k_0})^2$.

To verify them write $z=[0;a_{k+1},\ldots]$ and $r=q_{k-1}/q_k$,
so $g_k=z/(1+rz)$. Use 72 fractional digits for $z$ with
remaining tail in $[1/5,5/6]$. Check the first twelve cuts
starting at $k_0$ directly. The next twelve represent all
further cuts by adding multiples of 12. For these, enclose
$r$ using the reversed periodic digits after the head up
through the representative cut, followed by **any** tail in
$[0,1]$. The representative denominator is a lower bound
in its class. These bounds also work for intermediate and next
marked cuts reached in that comparison. The ratio
$q_i/q_k=d+br$ uses the right column $(b,d)$ of the fractional
map of digits $k+1,\ldots,i$. We use the two endpoints of
the $r$ enclosure. The record stores the cut index, phase and
an upper bound for the middle expression of (5) in units
of $10^{-7}$. The earlier finite part uses a 90-digit enclosure
of $x_*$ and a rational lower bound for the radical in $h_\sigma$
at the lower possible height, rounded down to 30 places.

## Necessity and sufficiency

By (4), the displacement $\epsilon(x-x_*)$ cannot exceed the
distance to the center of the first marked hole. The hole
test lowers this bound to its near edge. By (5) the next
marked hole extends past that edge and starts strictly closer
to zero. Induction gives the necessary bound
$$
 \epsilon(x-x_*)\le d_x(t)=c_k(t)/q_k^2
                 <\min(.01/q_{k_0}^2,.22/Q^2)                  \tag{6}
$$
for the last marked cut $k$ available at order $Q$.
For the second bound use the **next** cut, of denominator
strictly greater than $Q$. The first bound uses the decreasing
near edges. The same holds on the other arm. Thus the sum
constraint requires
$$
          0\le\epsilon(t-\tau)\le d_x(t)+d_y(t).                \tag{7}
$$
In particular $|t-\tau|<.44/Q^2<10^{-6}$. This last bound
is less than the half-gap length. Equality on the right
in (7) gives exactly (3) by (2). The admissible heights
in (7) form the interval from $\tau$ to (3). Indeed the
right side is positive at $\tau$, has Lipschitz constant
less than $.16$ by [the radius bound](../2026-12-29-cutoff/farey.md),
and is smaller than the left side at the midpoint.

Conversely take any $t$ in (7). All displacements
$0\le\epsilon(x-x_*)\le d_x(t)$ satisfy **every** denominator
test on this arm. Otherwise an offending reduced $p'/q'$ obeys
$$
  (q')^2 |x_*-p'/q'|<.22+.24<1/2.
$$
It is a convergent of $x_*$ by Legendre's criterion. The
convergents in the opposite direction have positive near
edges and cannot interfere. The ones in the desired direction
before the first mark are excluded as obstructions by item 3
and (6). Every later one with $q'\le Q$ has near edge at least
$d_x(t)$ by items 1 and 2, including the intervening unmarked
cuts. The endpoint itself is allowed. This proves the assertion,
also for the second arm. Choose two such displacements summing
to $\epsilon(t-\tau)$ to realize $t$. The radii and near edges
here are evaluated at the **actual** height $t$ throughout.

The strict part of (5) lowers at least one summand of (7) at
every new marked denominator. Uniqueness of the crossing proves
the strict change asserted after (3). The two arguments do
not presume that every rational of denominator up to $Q$
occurs at a distinguished position.
