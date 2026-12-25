# The genuine marked 4.1 fiber has dimension between 0.244 and 0.245

2026-12-25 JST, base main 688bf3a709898625e204203ef38fb0f0be33118f.
No new included interval or global spectral gap. The earlier exact
rational-point study already included 4.1; the new result is the
sharp dimension of its actual marked witness fiber.

Let $D$ be the set of left fractional values of all bilateral
classical words with marked Perron height exactly $t=41/10$ and
global height at most $t$. Both alphabets and all other heights
are included in this definition.

**Theorem.**
$$0.244<\dim_H D\le\overline{\dim}_B D<0.245.$$
The lower bound uses a strict noncentral-height margin and a
language which allows Lagrange realization of *every* admitted
exact pair by padding, not only formal rational sums. The upper
bound uses necessary bans for all classical witnesses, not the
lower language or a prescribed entrance. Thus the genuine exact
4.1 arm fiber is substantially thinner than the separate exact
4.3 fiber (dimension between 0.315 and 0.317).

In particular recombining arbitrary left and right arms of exact
4.1 witnesses, even ignoring all noncentral heights of the mixed
word, gives an upper box dimension less than 0.49. These statements
do **not** show 4.1 is not an interior point of either spectrum:
nearby marked heights need not be obtained by mixing exact 4.1 arms.

## Explicit exact common witness (independent of the dimension estimates)

Take the marked digit 3 with outward left and right words
$$
 u a^\infty,\quad v b^\infty,
$$
where
- $u=121221122122$, $a=1122122$;
- $v=212212211221$, $b=2211221$.

The exact periodic fractional tails of $a$ and $b$ are
$(-41+5\sqrt{185})/46$ and $-1/2+5\sqrt{185}/74$ respectively.
Applying the stems gives
$$
 x=(1+\sqrt{185})/20,\qquad
 y=(21-\sqrt{185})/20,\quad x+y=11/10.
$$
witness.py checks these identities in $\mathbb Q(\sqrt{185})$
using only rational arithmetic: the positive tails are fixed by
their CF return matrices, and the physical arms are the stated
Möbius images. All noncentral digits are 1 or 2; their Perron heights
are less than 4 (in fact <=3.6 with two-sided ternary bounds).
Thus this bilateral witness has global height precisely 4.1.

For an explicit Lagrange realization, concatenate the finite blocks
$\operatorname{rev}(u a^m)\,3\,v b^m$ for $m=1,2,\ldots$,
with any all-1/2 separators if desired. All noncentral digits
remain 1/2 (height less than 4), and the marked heights converge
to 4.1 since their fixed outward prefixes grow on both sides.
The one-sided Perron limsup is exactly 4.1.

## 1. Exact outer and inner guards

Use $J=[5/19,19/24]$ and fractional maps $f_k(z)=1/(k+z)$.
At global height <=4.1 all digits are at most four, and a digit
four has Perron height at least $4+2/5>4.1$, so all digits are ternary.
A center digit 1 or 2 cannot reach 4.1. Thus the marked center is
3 and equality is $x+y=11/10$.

Each of the 1,159 words in necessary.bans is forbidden in **every**
such word: a designated digit 3 has rigorous lower Perron bound
strictly above 41/10, using both unrestricted ternary exteriors
$[1/4,4/5]$. audit_guards.py independently reconstructs these
exact lower bounds from the CF matrices, checks the stored
designated center and reflection symmetry, and confirms them all.
Enforcing these necessary bans separately in each arm gives a
covering superset of $D$; it need not ensure safety at the mark.

For the lower bound use inner.bans (415 reflection-invariant words)
and fixed stems $u,v$ from the explicit witness above.
The independent guard checks **every** legal radius-ten window
whose central digit is 3. It extends the two sides alternately,
pruning only a forbidden factor and stopping early only when
its exact upper Perron endpoint is strictly less than 4.09999.
If neither test passes it must extend until total arm length 20;
no unresolved such window exists. Receipt: 1,672 nodes,
796 forbidden nodes, 319 accepted windows, maximum checked
upper endpoint $1930797851/470927455<4.09999$.
Every noncentral 3 at distance >10 from the mark lies in such
a window wholly in its own legal arm.
**Every** other potential crossing position is fixed by the
two length-twelve stems: they consist exclusively of digits 1/2,
so there is no noncentral 3 within radius ten (and all 1/2
centers trivially lie below the cap).
The marked center alone is not required to obey the inner
language. Consequently any two arms in this inner language with
those stems and exact sum 11/10 yield an actual global Markov
height of 4.1, uniformly separated from every other height.

## 2. Finite rational equality graph and exact pressure

The same exact automata as the independent 4.3 fiber audit apply.
After prefixes $u',v'$, store the remaining rational Möbius
relation with integral matrix $(a,b,c,d)$ up to sign and determinant
of absolute value $10^2$, together with each arm's longest suffix
which is a proper prefix of a forbidden word. The edge test for
its bilinear equation $(cx+d)y-(ax+b)=0$ is the exact four-corner
test on $J^2$, plus the relevant digit's language legality.
The original deterministic policy reads left when $|c+2d|<20$,
otherwise right. The alternate form stores the bilinear coefficient
matrix and uses the different read test at $x=5/7$.
Both enumerate all reachable vertices to exhaustion and remove states
with no infinite continuation. Resource exhaustion is an error,
never a proof.

All exact pairs satisfy every corner and language test.
Conversely, at a feasible equation zero the ratio of the
absolute prefix derivatives is controlled by ratios of the finite
matrix coefficients: $|T'(x)|=100/(cx+d)^2$ is bounded above
and away from zero on the finite set of live equations at zeros
in $J^2$ (the denominator cannot vanish there). Both prefixes
therefore grow indefinitely along any infinite path; their
nested cylinders shrink to an exact sum pair. Cylinder sizes are
uniformly comparable to the reciprocal product $Q$ of the two
prefix denominators. Distinct paths first differing in a digit
give disjoint physical rectangles. In the inner graph all pairs
are genuine marked witnesses by the independent guard above.

When appending a digit $k$, its denominator multiplies by $k+r$
where $r$ is the current denominator ratio, updated by
$r\mapsto1/(k+r)$. More precisely initialize a ratio of $1/2$
on each arm, including the fixed stems in the initial products.
The accumulated product for a prefix matrix $(a,b,c,d)$
is $b/2+d$, between $d$ and $3d/2$ (the reversed word matrix
is its transpose), so it is uniformly
comparable to the continuant. The ratio stays in $J$.
Keep the six recent digits of each arm and
enclose the ratio by the reversed CF prefix hull; the alternate
uses the longer actual suffix if retained by its language context.
For a rational exponent $s$, outward round the operator weights
$(k+r)^{-s}$ to a grid $10^9$ by exact integer powers. In the
upper check use the smaller ratio endpoint and upper rounding;
in the lower use the larger endpoint and lower rounding.
A strictly positive integer vector $V$ with
$A_sV<V$ (upper) or $A_sV>V$ (lower) is then verified exactly.

For the upper, stop at first $Q\ge1/h$. Bounded ratios and digit
multipliers make all rectangle diameters comparable to $h$.
The strict upper inequality bounds the sum of true path weights
times terminal vector entries uniformly. Each stopped path has
weight at least a constant times $h^s$, so $O(h^{-s})$ such
rectangles cover the exact fiber. Strictness permits decreasing
the exponent slightly by continuity, giving strict upper box
dimension less than $s$.
For the lower, normalize each outgoing weight times its destination
vector entry to probabilities. The strict lower inequality bounds
the mass of each stopped path by a constant times $h^s$.
All stopped rectangles meet the line $x+y=11/10$, have disjoint
interiors and area comparable to $h^2$. Only a
bounded number can project to any interval of length $h$, since
the equality line then puts all their rectangles inside a square
of side $O(h)$.
Hence a probability measure on the inner exact fiber has mass
$O(h^s)$ in every ball of radius $h$. Strictness allows a slightly
larger exponent and gives strict HD greater than $s$.

The frozen checks certify upper $s=49/200=0.245$ and lower
$s=61/250=0.244$ in both implementations. See the four receipts;
all signs and margins are exact.

## 3. All guarded inner witnesses also admit Lagrange realization

The inner language's bi-infinite live graph has 2,302 vertices and
5,249 edges. The independent graph implementations agree every
live vertex reaches the all-2 self-loop, and in fact each can
be padded by at most four digits before an infinite all-2 future.
Their exact outward height DP also gives a global cap below 4.09999
for this SFT: original 100 rounds cap 4099989977730838612/10^18,
alternate 96 rounds dyadic cap 4726966613998431480/2^60.

For any fixed exact pair in the guarded inner fiber, take progressively
longer outward prefixes of both its legal arms (longer than the
finite state count). The reached state of each prefix is live:
it has an infinite continuation from the real arm, and the long
path from the initial state must have repeated a vertex in its
past, giving an infinite past by repeating that cycle.
Pad each prefix to all-2 using the audited path of length <=4,
and then add at least twenty 2s. Reflect the padded left prefix,
insert the marked 3, and put the padded right prefix after it.
Concatenate these blocks in increasing prefix length. Every
radius-ten window not crossing a marked 3 lies wholly within one
of the two allowed padded arms, its reversal, or an all-2 seam.
A window touching the mark at a different 3 is impossible by the
fixed stems. Hence all noncentral heights lie below the cap, while
marked heights converge to 4.1. Extend the concatenation on the left
by an infinite all-2 past; the one-sided finite backward tails differ
from these bilateral tails by a uniformly vanishing CF-cylinder
diameter as the position tends to infinity. This gives an explicit
one-sided Lagrange limsup construction for each guarded inner pair, without
assuming that its bilateral word is itself recurrent.

The lower theorem thus concerns actual exact witnesses with a strict
margin and a common L/M realization, not merely solutions to the
unconstrained outer equation. The dimension is of the arm-value
fiber; no claim is made that its projected set of Perron heights
contains any interval.

## Replay

```sh
python3 -B audit_guards.py . | diff -u audit-guards.json -
python3 -B witness.py | diff -u witness.json -
python3 -B fiber.py 41/10 necessary.bans '' '' 6 1 300000 .245 | diff -u upper-original.json -
python3 -B fiber.py 41/10 inner.bans 121221122122 212212211221 6 0 300000 .244 | diff -u lower-original.json -
python3 -B fiber_alt_history.py 41/10 necessary.bans '' '' 6 1 300000 .245 | diff -u upper-alternate.json -
python3 -B fiber_alt_history.py 41/10 inner.bans 121221122122 212212211221 6 0 300000 .244 | diff -u lower-alternate.json -
g++ -std=c++17 -O3 return_probe.cpp -o /tmp/return410
/tmp/return410 inner.bans 100 | diff -u return-original.json -
g++ -std=c++17 -O3 return_independent.cpp -o /tmp/return410alt
/tmp/return410alt inner.bans | diff -u return-alternate.json -
```
The exact guard checks replace all trust in ban-list discovery.
No prior interval ledger, figures, Lean or upstream files changed.
