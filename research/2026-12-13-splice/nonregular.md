# Nonregular sublevels at explicit algebraic heights

A shift is sofic if it is represented by a finite labeled graph.
Its language of finite factors is then regular. We give a dense
set of explicit types of nonsofic thresholds inside the covered
interval. This is stronger at these thresholds than failure of
finite type. It concerns the full set $X_t$ and leaves the use
of a smaller regular language for positive proofs unrestricted.

## A general obstruction

Suppose a word has a unique maximizing site of height $t>4$,
and on both ends is eventually constant $a\in\{1,2\}$. Then
$X_t$ is not sofic. The assertion holds on the full alphabet of
digits possible below $t$.

Indeed write the word about its maximum as
$a^\infty\operatorname{rev}(U)cV a^\infty$ with finite arms
$U,V$. Set $b=3-a$ and $\xi=[a^\infty]$. Insert a stop $b$
on each side after $i,j$ copies of $a$ beyond $U,V$. Look at

$$
 b\,a^i\operatorname{rev}(U)cV a^j b .
$$

For arbitrary infinite extensions with bounded digits, the
fractional tail starting with $b$ lies on one fixed side of
$\xi$ at a distance bounded below by a positive constant.
For $a=1$ it is at most $1/2$, for $a=2$ it is at least $1/2$.
After the $i$ common digits and $U$, the displacement has a
sign depending on parity and magnitude between fixed positive
multiples of $\xi^{2i}$. Indeed $f_a(z)=1/(a+z)$ satisfies

$$
 \frac{f_a(z)-\xi}{f_a(z)+1/\xi}
 =-\xi^2\frac{z-\xi}{z+1/\xi}.
$$

The fixed prefix map has derivative bounded above and away
from zero on $[0,1]$. The same estimates hold on the right.

Choose a parity for $i$ giving negative displacement and one
for $j$ giving positive displacement. When $j-i$ is sufficiently
large, filling both ends by $a$ gives a word in $X_t$ for large
$i$. All other positions in the finite core have strict slack,
and digits 1 or 2 always have height below 4. When $i-j$ is
sufficiently large, every extension gives height above $t$ at
the mark. Take an infinite sequence of left lengths with the
chosen parity spaced far enough apart. Between any two choose
a right length of the required parity far from both. Appending
the same right part distinguishes these left prefixes. Hence
the factor language cannot be regular.

## Density in each of two fixed quadratic fields

In every open subinterval of $[4.343896680136368212,4.52]$
there are irrational thresholds $t\in L\cap M$ as above,
both with $t\in\mathbb Q(\sqrt5)$ and, separately, with
$t\in\mathbb Q(\sqrt2)$.

Here we use a feature of the inclusion proofs beyond membership.
The certified witnesses can be approximated in maximum by finite
words with both ends filled by twos. For the low end see the
[new joins](../2026-12-13-selective-pair/README.md#infinite-realization),
[the adaptive bins](../2026-12-12-adaptive-bins/README.md),
[the R7 guard](../2026-12-05-r7-sharp-floor/README.md) and
[the preceding pads](../2026-12-03-w13-closed/README.md).
The [mixed](../2026-11-27-mixed-floor/README.md) and
[short bans](../2026-11-24-short313-sqrt20/README.md) also
use twos beyond the respective pads. At the upper end use the
[double separator](../2026-11-22-twofour/LAGRANGE.md), including
the finite core with two 4s, and the
[pinned proof](../../upstream/Markov_interior/old/PROOF.md#4-lagrange-membership-and-bulk-endpoints).
The intermediate proofs in the [registry](../../data/intervals.json)
use the same operation with their own pads. It suffices to take
points in the interiors of the individual intervals. Cut long
centered blocks, use their verified pads and keep the terminal
twos forever. Limits of shifts far from the mark are ordinary
and limits near the mark are shifts of the original word. Hence
the maxima converge to the target. The same reasoning applies
to the new splice witnesses whenever their marks dominate the
ordinary bound.

Fix one such finite word $W$ with all-two ends and maximum in
the desired open interval. Keep sufficiently many twos at each
end, absorbing them into $W$. Change the exterior on the right
to $a^\infty$, and on the left, read outwards, to
$a^m b a^\infty$. Only sites in $W$ can give the maximum,
which remains in the desired interval, by uniform shrinking
of the cylinders and the bound of 4 outside $W$.

There are only finitely many ties to avoid. Regard the left
fractional exterior $x$ as variable and the right one as fixed.
At any site in $W$ its height is a constant plus a prefix
map of $x$. At a later site the variable part is the earlier
one composed on the outside with further digit maps. Each
such map has absolute derivative strictly below 1 on positive
arguments. The difference of two site heights therefore has
derivative of constant nonzero sign. Each pair ties for at most
one $x$. The values $x_m=f_a^m f_b(\xi)$ are distinct, so all
large $m$ give a unique maximizing site.

All heights in $W$ belong to $\mathbb Q(\sqrt{a^2+4})$.
They are irrational for all sufficiently large $m$. Indeed
the conjugate of $\xi$ is $-1/\xi$, and $f_b(-1/\xi)$ is
different from that repelling fixed point of $f_a$. Thus both
$x_m$ and its conjugate tend to $\xi$ by the displayed identity.
At any fixed site the left contributions to the height and
its conjugate approach one another. The fixed right contributions
are distinct since the right prefix map is injective on the two
conjugates. There are finitely many sites. This proves the
irrationality claim, and increasingly long copies separated by
$a$ give the Lagrange realization. Apply the obstruction above.

## The smaller members of the golden family

For $n\ge3$ let $Q_n$ have mark 3 and outward arms
$1^n12\,1^\infty,\ 1^n21\,1^\infty$.
These are strict maxima in $L_3\cap M_3$ and the preceding
obstruction applies. Their marked realization is unique up
to reversal for **all** $n\ge3$. The
[earlier proof](../2026-12-13-golden-tangent/inner.md) gives
$n\ge16$. To cover the rest, [small.py](../2026-12-13-unequal-tangent/small.py)
uses 1,789 nodes over $3\le n\le15$. It encloses each center
by applying both prefix maps to the same rational bracket for
$\alpha$ (their parities agree). Split the wider ternary arm
until the central interval misses the bracket enlarged by
$10^{-15}$ or the required two prefixes and five more ones
on each side are forced. At $n=4$ discard also two nodes where
a visible 3 already exceeds the enlarged upper bound.
[Exact counts](../2026-12-13-unequal-tangent/small.json).

In the [first exact subtraction](../2026-12-13-unequal-tangent/nested.md#recovering-the-words)
we now have $Z=0$, $|p_0|\le r^3$, and each remaining tail
coordinate has magnitude at most $0.422r^5$. If the lesser
count $k$ is finite, the sign comparison bounds $|Z|$ below by

$$
 r^k\left(\frac{0.191}{(1+v)(1+e)^2}-
           \frac{0.422r}{(1-v)(1-e)^2}\right)>0.02r^k,\quad
 v=0.139\cdot0.422r^5,\quad e=0.422r^3/\sqrt5 .
$$

Thus both counts must be infinite. The normalized distance to
$2+\sqrt5$ is in $(0.153,0.174)$ by the same denominator bounds,
so the points are distinct and approach it from alternating sides.
No conclusion for $n=0,1,2$ follows from this test.
