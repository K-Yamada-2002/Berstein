# Alternation along an open gap

Write $K_t$ for the one-arm survivor set on the circle as in
[the independent test](thresholds.md), and use $4<t<5$.
It is compact, increasing and contains $[0;\overline2]$.
At the endpoints of a forbidden interval of denominator $q$ one
has the equality
$$
     t=\phi_{p/q}(x)=\frac{1}{q^2|x-p/q|}+x-p/q .
 \tag{13}
$$
Use the lift near the indicated rational. Only the small
displacements are used. The whole product test is
$K_t\cap(t-K_t)\ne\varnothing$ exactly at $t\in M$ by the
[circle criterion](../2026-12-28-forms/criterion.md).

## The unique irredundant family

Let $D,F$ be any two disjoint nonempty closed sets of the circle.
List their points cyclically by color, combining consecutive
points of one color into a single run. More precisely, two points
of $D$ are in the same run when they are in the same component
of the complement of $F$, and likewise for $F$. The runs are
finite in number by positive separation and alternate. If there
are $N$ of each, then $N$ is the largest number of pairs of
alternating representatives around the circle.

The unique irredundant cover by components of the two open
complements consists of the $2N$ components meeting the opposite
color. They are necessary to cover that color. They suffice
on each remaining open interval between points of the two sets
as well. If the endpoints have like color the closed interval
lies in one of the selected components. Otherwise the open
interval together with either one endpoint belongs to a
selected component. This proof uses full components, and does
not count how many single rational holes are needed.

On a gap of $M$ the count $N(t)$ for $K_t,t-K_t$ is
nondecreasing. At a larger parameter the same representatives
are still available. During the translation between the two
parameters no collision can occur by monotonicity and
disjointness. On each compact subinterval there is uniform
positive separation by closedness of the incidence relation,
so the count is bounded. Also $K_t$ is continuous from the
right in Hausdorff distance by nestedness and the closed
relation. Hence $N(t)$ is right-continuous, and locally has
only finitely many jumps.

## Where a jump is possible

In fact every jump in an open gap of $M$ in this range is at a
rational number or a quadratic irrational. This statement is about
the count. The set $K_t$ itself can have finer changes.

Take a compact parameter interval $[l,h]$ strictly within the gap,
with $4<l<h<5$. For $x\in K_h$ the heights far along the arm with
initial inward value $1/(h-x)$ are uniformly bounded by some
$d_0<l$. Otherwise take any $d_0<l$ still in the gap and a
sequence of sites arbitrarily far out with height above $d_0$.
A subsequential bilateral limit there has maximum in $[d_0,h]$,
impossible. This uses the uniform contraction on long words,
and the common alphabet. In particular one may choose a fixed
long window and a starting index so that every window seen
thereafter in $K_h$ forces height strictly below $l$ at its
center for all exterior tails in $[1/5,5/6]$. Choose the starting
index beyond the window radius.

Require just these finitely many allowed windows after that
index to define a fixed set $D$ of fractional tails. It has a
finite directed graph presentation with a finite initial part.
For $l\le t\le h$,
$$
 K_t=D\ \cap\ \{\text{survive the one-arm holes through denominator }Q\}
 \tag{14}
$$
for one finite $Q$. Indeed the remaining early sites have
uniformly bounded preceding continuants, and every later site
is safe by the windows. Conversely $K_t\subset K_h$.
All bilateral paths of the eventual graph have supremum below
$l$, uniformly by the finite window test. They thus lie in the
sublevel at the lower endpoint $a$ of the gap. The upper box
dimension of $D$ is at most $d(a)$, using the
[pressure calculation](../2026-12-28-components/support.md#1-dimension-facts).
One can remove a bounded initial part before applying it, since
each sufficiently long initial path repeats a vertex and the
continuation therefore admits an infinite past.

If no equality (13) occurs for a point of $K_t$ in (14),
then $K_t$ is locally constant as a set. Indeed a sequence of
changes arbitrarily close to $t$ would give such an equality
by compactness and the finite list. Consequently parameters of
nonconstancy in an interior compact window have upper box
dimension at most $d(a)<1$. They lie in finitely many Lipschitz
images of compact portions of $D$ under (13), away from the
poles. The strict inequality follows also from the uniformly
missing digit intervals of the bounded alphabet, giving a fixed
relative gap in each cylinder by bounded distortion. This is a
local statement within the gap.

For a jump of $N(t)$, some $x\in K_t$ does not lie in the closure
of the union of earlier $K_s$. Otherwise approximate a finite
alternating list from the left. The point $x$ must satisfy at
least one equality (13), by (14). If it satisfies two distinct
ones, the [two-endpoint identity](../2026-12-28-forms/criterion.md#3-exact-finite-events)
makes $x-t/2$ and $t^2$ rational. Since $x$ is irrational this
makes $x$ quadratic with conjugate $x-t<-1$. Then $1/x$ is a
reduced quadratic irrational, with purely periodic expansion.
The conjugate gives the inward endpoint of its periodic extension
by the [single-arm comparison](../2026-12-28-conjugates/README.md#1-a-comparison-for-a-single-quadratic-arm).
In detail, $1/(x-t)$ is the negative inward fractional tail at
the first digit. Thus the forward periodic heights are at most
$t$ and the preceding cut has height $x-(x-t)=t$. This contradicts
the gap.

With just one equality, every other finite test has strict
slack. On one side arbitrarily close to $x$ the equality test
is strict in the favorable sense. If points of $D$ on that
side approached $x$, each would survive at a slightly earlier
parameter, impossible. Thus $x$ is a one-sided endpoint of $D$.
Fix a sufficiently long prefix at $x$. The extremal continuation
in the eventual finite graph is eventually periodic by the
first-digit rule, tracking subsets of states if needed.
Therefore $x$ is quadratic and (13) gives the asserted degree
bound on $t$.

## A criterion for the proposed interval

Berstein's inclusion is equivalent to
$$
       K_u\subsetneq K_v
         \qquad(4.1\le u<v\le4.52).                            \tag{15}
$$
For necessity take a periodic maximum $t\in(u,v)$. Such values
are dense in $L$ by the same periodic approximation as in the
[visit proof](visits.md), using a subsequence tending to the
limsup itself. Center this period at a maximum. Its forward
arm lies in $K_t$, with a hole equality at the next copy of
the maximum. The equality point is strictly forbidden at $u$.

For sufficiency, if $M$ missed any part of the interval it
would miss an open subinterval. Formula (14) and local constancy
off a set of dimension below one would contradict (15).
Use the [support argument](../2026-12-28-components/README.md)
to pass from inclusion of the whole interval in $M$ to inclusion
in $L$. A flat subinterval of the arm dimension could contain
only a set of Markov values of packing dimension below one.
This last implication uses the support theorem on its stated
range. The criterion still requires *all* $u<v$. Strict growth
for one finite list of parameters does not settle it.

## Full component lists on the four gaps

Take $s$ anywhere inside one of the four gaps. Use $D=K_c$ and
$F=s-K_{c'}$ with **independent** $c,c'\ge4.5210389$.
For ranks 1,2,4 allow $c,c'\le4.5221$. For rank 3 require
$c,c'<P$. The two sets are disjoint by the common reduction
and the independent threshold at $P$, increasing both ceilings
to their maximum when needed.

The following are the exact representatives of the selected
components of $D^c$, in increasing order with 1 representing 0.
A representative is the rational of least denominator in the
component. For $F^c$ reflect this same list by $s$. In the table
$D_0$ denotes just the six listed fractions, to which the entries
of each row are added and sorted.
$$
          D_0=\{1/4,\ 2/7,\ 11/15,\ 3/4,\ 11/14,\ 1\}.
$$

|Rank|Additional representatives|Total components|
|---|---|---:|
|1|none|12|
|2|$47/64,\ 85/108$|16|
|3|$47/64,\ 36/49,\ 37/47,\ 100/127$|20|
|4|$47/64,\ 133/169$|16|

[chain.py](chain.py) uses one rational point $s$ inside each
gap. Form outer cylinders from the 17 bans and common inward
test, retaining every possible tail under either ceiling.
Subdivide each cylinder overlapping one of opposite color on
the circle. This terminates by depth 8 at these test points.
The remaining closed intervals separate by color. The point 0
is missed and the two end groups in linear order are combined
as a single reflected run. Check the pairing under reflection.

For each unreflected group take witnesses in $K_{4.5210389}$
from the outer cylinders, following a prefix by a constant
digit. The actual inward value is enclosed as in (14), then
advanced by each digit. After 12 copies of the final digit,
enlarge the current interval to the hull of itself and its
next image. Check invariance and the height bound for the
whole future there. This gives witnesses in every group, also
after reflection, so the run counts are exact.

For two successive unreflected groups, bound the end of the
first group from below by a witness, and the beginning of
the next from above by another. Use outward enclosures and
lift across 1 as necessary. In the entire intervening
interval enumerate rationals by increasing denominator and
check that the first has no tie and lies strictly **between
the outer groups**. It is in the selected component containing
the intervening reflected run. It is minimal even on the
larger interval, so the representative is forced.

Finally keep the ceilings fixed and move $s$ throughout its
gap. There is no collision, so the same components of the
fixed unreflected complement contain the same reflected
points, and conversely after undoing the reflection. This
proves the uniform claim, including $c=c'=s$ in each gap.
The finite list of representatives does not assert that the
individual holes around those fractions alone cover.
