# Two peaks in an even primitive period

Use $w=31\,2^r13\,2^s$ with $r,s$ even and at least 2,
$n=r+s+4$. Call the two 3s first and second in this order.
The gaps between them are $d=r+3$ and $e=s+1$, both odd.
The period is primitive since a proper power would have
to interchange the two 3s, which have different following digits.
Reversal preserves the orbit and exchanges the two 3s,
so their heights coincide.

At the first 3 put
$$
 x=[0;\overline{2^s31\,2^r13}],\qquad
 z=[0;\overline{1\,2^r13\,2^s3}],\qquad b=3+x+z .
$$
The first arm above reads backwards from the first 3 and
the second reads forwards. At the other 3 the arms are exchanged.
We have $.409<x<.415$ and $.702<z<.708$. Indeed start
with the two enclosures from `223` and `12213` and note
that each additional pair of 2s draws its input monotonically
towards $\sqrt2-1$. The latter limit has image $1/\sqrt2$
under $F_1$. The bounds imply $4.1<b<4.123$.

Use the same $P_X,P_Y$ and function $g$ as in the
[odd case](odd.md), formed from the same exteriors $X,Y$.
This time put
$$
 \Lambda=(T+\sqrt{T^2-4})/2,\quad \theta=\Lambda^{-2},\quad
 A=1+\frac b{P_X-3-x},\qquad B=1+\frac b{P_Y-3-z}.
$$
Here $T=\tau$ since the period is even. We have
$\Lambda>100$ from the product of the digits alone and
$1<B<A<3$ by $P_Y-P_X>.708-.409$. The two costs are
$$
                      E=R=\frac b{1-B\theta}<4.1255 .
$$

To prove this, take any departure to the right at height at most
4.1255 and use the last old 3 whose height **increases**.
It exists because the signs alternate between successive 3s.
Earlier increases are smaller by contraction. There are at most
$n$ positions from that site to the first mismatch, counting
the mismatch and excluding the site itself, since the next
3 of the same phase would also increase if still present.

For a first 3, the latest possible mismatch making an increase is
at distance $n-1$, substituting 1 for 2. Distance $n$ would
require increasing a 3. For a second 3 it is at distance $n-2$,
substituting 3 for 2, since distance $n-1$ would require
decreasing a 1. Each type of latest mismatch is after a 2.
By alternating order, changing earlier to make an increase
always gives a strictly greater height there.

The smallest possible increases at these two latest positions
are $b\,g(A\theta)$ and $b\,g(B\theta)$ respectively. Indeed
use $X$ or $Y$ at the mismatch, just as in the
[cancellation formulas](odd.md#cross-ratios-and-the-first-mismatch).
The complete-period coordinate multiplier is now positive
$\theta$, with fixed points $z,-3-x$ at the first 3 and
$x,-3-z$ at the second. The minimizing choice is the second.
It is unique. Any intervening old 3 is lowered and all new
sites are safe. Reversal proves the other direction. This
establishes the order $T^{-2}$ for the excess.

## Longest match at height $b$

A proper finite maximal match has at most two threes, by the
[three-site inequality](../2026-12-28-departures/isolation.md).
For a single 3 its length is at most $n-1$. For two 3s the exterior
change on each side must strictly lower the near 3. Indeed
if it raises that site, the farther exterior must lower it
by at least as much. At the other site the signs reverse,
the former change shrinks and the latter grows, contradicting
the cap. Neither arm can have zero change because of the
actual mismatch on that side.

For the pair first, second, the two exterior periodic strings
start with $2^s3$. The latest possible lowering mismatch is
at distance $s$, changing 2 to 1. This gives at most
$d+1+2(s-1)=n+s$ positions. For the pair second, first, the
exteriors start with $1\,2^r13$, so the latest choice is at
distance $r+1$, changing 2 to 3. This gives at most
$e+1+2r=n+r-2$ positions. The comparisons are again by the
parity of each distance.

Both lengths are attained. In the first case put $X$ at both
mismatches, in the second put $Y$ at both. Symmetry gives
identical amounts of decrease at the near sites. At each site
the increase from the opposite end is strictly smaller by
contraction through the matched segment. The sites in the
exteriors obey the bounds already checked. This proves the
claimed exact maximum.
