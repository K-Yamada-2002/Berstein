# Exact even thresholds from four possible exteriors

Keep the notation of the [local identity](identity.md).
Write $n=2k$. We may suppose $H\le4.5$.
For either end, let $z$ be the tail after its exterior `313`,
$w$ the one at the other end. Set $K(s)=1/2-f(s)$. Then
$$
 S(r)=E^k(K(w))
$$
since $f^{-1}g(w)=-f(w)$. As $r<\tau$, the inequality
$z\le E(S(r))$ gives $z<z_0$. It gives $w<z_0$ as well.
Both exterior fractions are strictly larger than $x_0$.

## The candidate and its ordering

Use the words $A,Q$ in the [table](README.md). Define
$$
 c=[0;31,A,\overline Q],\qquad z_c=E^k(c),
 \qquad x_c=g(z_c),\qquad M_k=4+x_c+f^{2k-1}(x_c).
$$
Write $U_c=15/4+E^k(K(z_c))$, $V_c=15/4+z_c$. We have
$$
 6/23\le c\le11/39 < .287<K(z_c)< K(z_0)<.289<11/38 .
 \tag{2}
$$
Indeed $z_c$ lies between $.7$ and $z_0$, and $c$ starts with
`31`. Thus $U_c>V_c$, and the second 3 is strictly lower than
the endpoint 4. Moreover
$$
 4.5-M_k=E^k(E(c))-E^k(K(z_c))>0. \tag{3}
$$
Since $E(c)>.7$, both sides of the difference are separated
before applying $E^k$. This also shows strict increase of $M_k$
even where the chosen period changes. More explicitly, on
$[.2,.8]$ the derivative of $E$ is at most $1/225$ and the
ratio of maximum to minimum derivative of $E^k$ is below 3.
For the latter note that the bottom row $(a,b)$ of its matrix
satisfies $0<a/b<1$, so the distortion is at most $(1.8/1.2)^2$.
The initial difference in (3) is between $.4$ and $.6$.
Hence the next difference is at most
$3\cdot .6/(225\cdot .4)$ times the current one.
In particular $M_k\to4.5$.

## The gap forcing a common prefix on both arms

Suppose $H\le M_k$. Taking $x\ge y$ as before, we have
$$
 4+x+f^{2k-1}(x)\le H.
$$
By monotonicity $x\le x_c$, so at **each** end $z\ge z_c$.
We claim $z<E^k(11/38)$ at each end.

In (1) we have
$U\le U_{\max}=15/4+E^k(K(z_0))$ since $w\le z_0$.
Hence the upper bound on the second 3 implies
$$
 z\le E^k(K(z_c))+
   \frac{E^k(K(z_0))-E^k(c)}{16 V_c U_{\max}}.
$$
Both factors $V_c,U_{\max}$ exceed 4. On $[.2,.3]$ the same
distortion bound for $E^k$ is below 2. Consequently the last
term is at most
$$
 \min_{[.2,.3]}(E^k)'\,\frac{2(.289-6/23)}{256}
 <\min_{[.2,.3]}(E^k)'\,(11/38-.289),
$$
which proves the claim by (2).

The entire interval $[E^k(c),E^k(11/38))$ lies in the cylinder
of $(1213)^k$. Its inverse gives a fractional tail in
$[c,11/38)$. This tail starts with `31`. Indeed it must start
with 3, and `32` or a larger second digit gives at least
$11/38=\min F_{32}(J)$. Thus both exterior fractions begin with
$$
 313(1213)^k31.
$$
After this forced `31`, the remaining fraction must be **at least**
$[0;A,\overline Q]$, because $F_{31}$ is increasing.

## Exact verification of maximality and attainment

[The replay](runs.py) uses the rational hull $J=[1/5,5/6]$.
It obtains strict brackets of width $10^{-30}$ for $M_k$
at $k=1,2,3,4$ by retaining seven periods in each fraction.
Using the upper bracket for $k<4$ and $4.5$ for every $k\ge4$,
it excludes each first deviation giving a larger fractional
value after `31`. Such a deviation uses a smaller digit in an
odd position or a larger one in an even position, numbered
from 1. For $k<4$ at most 20 preceding digits are used, from
the two forced prefixes, the 4-run and the agreed digits.
For $k\ge4$ start only with the last $(1213)^4 31$, then use
up to 20 preceding digits as the agreement grows.

For each deviation, look for a position of the finite window
whose **minimum** height, with arbitrary tails in $J$ at both
ends, exceeds the cap. If needed, test all four continuations
and repeat down to at most four more digits. Every branch
finds such a position. It suffices to test through the initial
$A$, 20 further digits, and one period, since the last 20
digits and the parity then recur together. This leaves only
the candidate on both sides.

For the converse take that candidate on both sides. The two
endpoint 4s and the second 3s have already been treated. Up
to the final 3 of the $(1213)^k$ block, all other sites obey
the elementary upper bounds of [the odd case](identity.md),
with one extra case. The final 3 touches the next 3 and has
height at most $3+5/6+1/(3+1/5)<4.15$.
All these bounds are below $M_1>4.498$.

Starting with the 3 of the forced `31`, the replay uses at most
25 digits in each direction to bound every position through
$A Q^8$ then into a string of 2s. On the past side the test
for $k\ge4$ only assumes $(1213)^4$ before this `31`, and
uses $M_4$ as the lower threshold. For $k<4$ it uses the fixed
word back through the opposite preperiod as available. Every
upper bound is below the appropriate $M_k$ by more than
$5\cdot10^{-9}$. Since $8|Q|\ge50+|Q|$, the windows include
all pure periodic phases as well as each end of the repetition.
The same bounds hold with more periods or an infinite repetition.
This proves $H=M_k$ and the claimed uniqueness. In particular
$\mu_{2k}>T_{2k}$ by the strict inequality $U_c>V_c$.

## Lagrange interpretation

For any fixed even length take finite pieces centered on the
run with the same exterior prefix on either side, through $Q^j$
for $j=8,9,\ldots$. Concatenate them in that order, separated
by 50 copies of 2. At the two endpoint 4s and second 3s the
heights converge to their computed infinite-arm values.
The other sites obey the bounds just proved. A radius-25
window at an exterior 3 or 4 cannot see across the string of 2s.
Truncation of the one-sided past has vanishing effect, by
uniform continued-fraction contraction. The limsup is $M_k$.

Conversely, for any length, if a one-sided digit sequence has
finite limsup it has bounded digits from some point on.
If it contains infinitely many runs of that length, center
on successive such runs and extract a converging subsequence.
Both adjacent non-4 digits persist. At every fixed offset
the limiting bilateral height is at most the original limsup.
This gives the matching lower bound. Odd lengths use repetition
for the upper bound as above.

The least limsup for **unbounded finite** run lengths is also
4.5. The same compactness argument gives a half-infinite run
at a limiting transition. For attainment let $k$ grow from 4
to infinity in the even construction, using $j=k+8$ periods.
The height errors for the exceptional sites still vanish
uniformly since their distances from the cuts tend to infinity.
All other positions satisfy the same strict bounds.
