# What is lost by forgetting the opposite arm

Let $t=d+x+y$ be the central height in a bi-infinite word, with
arms read outwards. Write $\mu=1/(q|qx-p|)$ for the convergent
$p/q$ just before a digit on the $x$ arm, and
$\epsilon=\operatorname{sgn}(qx-p)$. The true height at that digit is
$$
 H=\frac{t}{|qx-p|\,|q(x-t)-p|}
   =\frac{\mu}{1-\epsilon/(t q^2\mu)} .
$$
Indeed the endpoints at the center are $x,x-t$. The continued
fraction change of coordinates through the preceding digits
and the inversion at this digit have bottom row $\pm(q,-p)$.
The difference of the two transformed endpoints gives $H$ by
the determinant formula. Equivalently this follows by appending
the opposite past in the continued fraction expression.
In particular
$$
 H\le t\quad\Longrightarrow\quad
 \mu\le \frac{t+\sqrt{t^2+4/q^2}}2 .
$$

For $t=4+b_*$ the [vertical theorem](README.md) gives
$\max(V(x),V(y))\ge C$ for **any** two arms making that height,
even before imposing a bound on other positions. With a central
maximum, $q\ge2$ gives $\mu<4.54<C$. At $q=1$ a lower
approximant gives $\mu\le H$. Hence the excess must come from
the exterior rational $1/1$ on one of the arms. The following
stronger constraint on a whole interval also follows directly
from the ternary hulls.

## A mandatory initial block

Take $4.48432\le t\le4.48442$ and a bilateral word of maximum
$t$ marked at this maximum. The
[mixed four threshold](../2026-11-26-first-mixed-four/README.md)
excludes 4. Alternatively, digits above 4 are impossible and
a 4 next to 1 or 2 gives at least $4+1/3+1/5$. At a transition
between 4 and 3 the fraction on the 3 side is at least $1/(3+5/6)$.
On the other side the fraction is at least $1/(4+1/3)$,
since if the neighbor is 4 the digit after it is at least 3.
Their sum exceeds $0.48442$. The all-4 sequence has height
$\sqrt{20}$, outside the range.

The central digit must therefore be 3. Each ternary tail is in
$[m,M]$ with $m=(\sqrt{21}-3)/6$, $M=3m$ by alternating
extremal digits. Each arm exceeds $.69$ since the other is at most
$M$. It starts with 1 followed by 2 or 3, because
$[0;1,1,\ldots]\le(1+M)/(2+M)<.69$.
Consequently the two complements $1-x,1-y$ start with digits
3 or 4 followed by ternary tails. Write
$I_w=F_w([m,M])$. Since $5-t=(1-x)+(1-y)$, we need to intersect
$5-I_u-I_v$ with the specified interval for the 21 unordered pairs
of words from `31 32 33 41 42 43`. Only `32 41` and `33 41` work
at the hull level. The largest endpoint below the interval comes
from `32 42` and is $4.484312622699079\ldots$. The smallest above
comes from `31 43` and is $4.484428938293732\ldots$.
[Two-digit replay](local.py).

Up to exchanging the arms, $x$ therefore starts with `131` and
$y$ with `122` or `123`. The height for $1/1$ on the first arm is
$$
 \mu=\frac{1}{1-x}\ge4+\frac1{1+M}
 =4.558257569495584\ldots>C.
$$
This is the only vertical convergent height larger than 4.54
on either arm, by the correction bound and the other initial
digits. It occurs at the 3 two places from the mark.
At that position $H=\mu-1/(t+1/\mu)$. Omitting the opposite
past can overestimate the height by more than $.2$ here.

The [known common interval](../2026-12-25-revisable/local/README.md)
includes these heights. They illustrate an obstruction to a
one-sided sufficient test for choosing witnesses, with no implied gap
in either spectrum. A supremum need not be attained on the original
word. The statement about the mark applies also after taking a
centered limit of positions approaching a finite supremum.
