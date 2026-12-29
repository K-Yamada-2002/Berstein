# Two marked sites for testing what a deterministic state remembers

Use the notation, scale estimates, regularity and guard in
[the three-scale construction](../2026-12-29-graphs/windows.md).
Fix $r=2^{-L}$ with $L$ large. Write $P=2s-\delta$, $h=r^P$,
$N=r^{-\delta}$. The implied constants below can depend on $q$.
A word is protected if all heights at its own positions are $<q$
under all ternary exteriors.

We construct a family of $\asymp N$ protected words $A_i$, each
of length $O(L)$ and weight $\asymp r^{2s}$. Together they have
$\gg L N$ designated cuts. A cut has a group, indicating the
same scale and the same prefix on the right arm. At each cut
we will have two protected alternatives to finishing $A_i$.
They are substantially **heavier** than $h$. We require the
following two ways to force high sites.

* For cuts in the same group with different indices $i$, one
  of the two splices of the original words at those cuts has a
  high site (height $>q$) at the original marker.
* For two different groups, one prefix can be continued by an
  alternative from the other cut to give a word with a high site
  at a second marker.

High sites specified here remain high under all ternary exteriors.

## The original words

Choose an ordered maximal $10r$-separated set on the left
projection of $\Gamma$. Its size is $\asymp N$. Index exact
pairs by this set. Use the [low marker construction](../2026-12-29-loss/number.md#the-geometric-version-of-the-conflicting-windows)
at each pair, stopping each arm individually at first scale
$\le r$, then adding a fixed number of digits on both sides.
This gives the words $A_i=L_i R_i$, with the central 3 at
the end of $L_i$. Each arm agrees with the initial exact pair
through its stop. The endpoints are recoverable from the center.
All other sites have a uniform guard. At the center the height
is $q-O(r)$ and strictly below $q$.
If $j>i$ the word $L_j R_i$ has central height $>q$ by the
separation and diameter bounds. Its only high site is the center
by the mixed guard. Each of $L_i,R_i$ separately identifies $i$.
These are the same properties used in the
[earlier state bound](../2026-12-29-loss/states.md).

## Loops in one stream

Use stream 1 of the recurrent graph for the **right** coordinate,
by symmetry. Take the fixed entrance $E$ to the vertex $a$ in
[the computation](reversal.json). There are three return words
of equal length, distinct on this stream. Write $Z$ for the middle
one when ordered by **reversed** cylinders, and $Z_-,Z_+$ for
the smaller and larger ones. Any exterior arguments in
$J=[1/4,4/5]$ give the same strict order with a fixed positive
gap. We also use two return words distinguished in forward order.
Any vertex can be reached from $a$ with either parity of emitted
length by bounded paths.

For every small $u=2^{-k}$ there are $\gg u^{-\delta}$ distinct
return words $U$ at $a$ of scale comparable to $u$.
Indeed the tails from $a$ have at least this many separated
prefixes up to constant factors at first crossing $u$.
To see the lower bound without assuming regularity at every
vertex, choose one of the finitely many entrances with positive
projection measure (use Ahlfors measure on the full projection).
After removing its prefix, prepend one fixed access from $a$ to
its terminal vertex. The resulting measure on tails from $a$
has positive mass and the upper ball estimate $O(u^\delta)$
by the bi-Lipschitz prefix changes. Stop each prefix in this
family and append a bounded return to $a$ using a chosen lift.
The prefixes at the stop are prefix-free, so no count is lost.
The upper bound $O(u^{-\delta})$ follows also from the
[factor estimate](../2026-12-29-graphs/windows.md#two-useful-consequences).

## Enough cuts

Use $L/20\le k\le L/10$ in a progression of sufficiently large
constant step, fixed below. For each such $k$ and $U$, cut after
the right prefix
$$
                         w=E Z U .
$$
Choose the larger of the two forward continuations after $w$
in the order of the **full right fraction**. Denote it by $H$,
and the other by $T$. They have fixed equal length. The two
cylinders $wH$ and $wT$ have gap $\gg u$. Thus $wH$ is
attained in the projection of $\Gamma$, and a ball of radius
$c_1u$ around a witnessing point on this projection meets only
that cylinder. This follows from separation at the first differing
digit, including all shorter prefixes. Use $c_1$ sufficiently
small. Reflection $x\mapsto q-3-x$ identifies the two projections.
By regularity and maximality at least $c_2(u/r)^\delta$ of the
indexed exact pairs have right arm starting with $wH$. In fact
the balls of radius $10r$ centered on the net cover a ball of
radius $c_1u/2$ in the projection. The right arms of all their
$A_i$ still start with $wH$ since $u/r\to\infty$.

We may require the reversed cylinders of the retained $w$ on
a given scale to be mutually separated by $D u$, for any fixed
large $D$. Each word has only $O_D(1)$ neighbors to remove.
Indeed scales are comparable to $u$, cylinders of incomparable
words are disjoint and have length $\gg u$, and any nesting
chain has bounded length. The same conclusion follows by
grouping at first crossing a fixed multiple of $u$.
A given index occurs for only boundedly many $w$ on this scale
by the length bound on a nested chain. If necessary keep one
such assignment per index on the scale. Thus we still have
$\gg N$ cuts on each scale, and $\gg NL$ cuts in all.
A group is the pair $(k,w)$.

For a cut in $A_i$ write $p_i$ for the fraction of the past read
backwards from the cut, starting with the reverse of $w$, then 3
and the rest of the reversed prefix. The exterior is arbitrary.
Cuts at different scales $u>u'$ have
$$
                         |p_i-p_j|\gg u                           \tag{1}
$$
uniformly in all exteriors, provided the scale step is large
enough. In fact $|w'|-|w|$ must be larger than any prescribed
constant if $w'$ **ends in** $w$ and the scales are sufficiently
far apart. This is the lower product estimate for scales.
If $w'$ and $w$ do not agree up to the whole shorter word
when read backwards, first-difference separation already gives
(1). A proper suffix of $w$ cannot have the smaller scale $u'$
up to the fixed constants when the step is large. In the
remaining case, agreement up to and including the old marker
of $i$ and a fixed large number of digits beyond it puts an
interior site of $A_j$ within the uniform guard margin of $q$,
impossible. Indeed the further arm from this site toward the
cut also agrees for $|w|$ digits, which tends to infinity.
This site differs from the marker of $j$. The first difference
therefore occurs within a bounded extension of the reversed
$w$, proving (1) again. The constant in (1) can be fixed before
the final increase of the scale step.

## Two possible continuations

Write $w^*$ for reversal and $F_w$ for prepending $w$ in
continued fractions. Fix a cut and either parity for the
length of a string $B$ to be chosen. We construct a
continuation beginning with $T B^*$, then a second 3,
then one more outward arm. The past fraction at that second
marker is
$$
                            F_{B T^*}(p_i).
$$
It is important to be able to make this map increasing or
decreasing. Choose $Z'$ from $Z_-,Z_+$ so that replacing $Z^*$
by $(Z')^*$ after $B T^* U^*$ **increases** the fractional value,
regardless of tails. This choice uses only the prescribed parity
and known lengths.

The word $Z' U T$ is emitted on a recurrent path.
By the [reversal test](reversal.py), the word
$T^* U^* (Z')^*$ also occurs on this stream in the recurrent
graph. Take an access to this last occurrence from $a$, preceded
by $E$, to form $B$ with the chosen parity and bounded length.
Allowing the rest of the path to continue, we obtain an exact
pair at the second marker whose left coordinate $x$ starts with
$B T^* U^* (Z')^*$. Thus
$$
                    c_3 u\le x-F_{B T^*}(p_i)\le C_3 u .        \tag{2}
$$
The constants can be fixed for all cuts and choices of sign.
This uses the fixed gap between reversed loop cylinders, bounded
access length and $\ell_U\asymp u$.

For the new right arm take the partner of $x$ through its first
stop at $c_4u$, with $c_4$ sufficiently small. As in the
[low word construction](../2026-12-29-loss/switch.md), use the
common graph until this prefix has been reached, then a bounded
path to a binary continuation. Add a fixed large number of
further binary digits and stop. The runs on each stream are
bounded and a binary cycle is reachable from each state, so this
changes scale by at most fixed factors. Any exteriors give
right coordinate within $c_4u$ of $q-3-x$. By (2) the height
at the second 3 is below $q$ with deficit comparable to $u$.

Keep the entire original $L_i w$ before this continuation.
The first 3 now has height below $q$ with deficit comparable
to $u$ as well, since $wT$ lies below $wH$ and the original
deficit was $O(r)$. All other sites have a uniform positive
guard. For sites up to the midpoint of $U$, compare with the
original $A_i$. The changed continuation is at distance tending
uniformly to infinity. For later sites compare with the exact
pair at the new marker using its chosen binary continuation.
The disagreement toward the left is far away, as both words
share $U T B^*$. On the right the binary extension permits
arbitrary exteriors by the same uniform guard argument used for
$A_i$. In particular the two altered words are protected, and
their only sites within a sufficiently small fixed distance of
$q$ are the two specified markers. Both are at distance $\gg L$
from either end and from each other.

If two cuts belong to different groups on the same scale, use
one of these continuations with the parity making the past
from the other prefix give a larger value. Separation by $D u$
and the uniform lower derivative bound for $F_{B T^*}$ make
the new center high for large enough $D$. At different scales
apply the continuation of the cut with the **smaller** $u'$
to the other prefix. Use (1), (2) and choose the scale step
large enough that the increase dominates $(C_3+c_4)u'$.
The sign works uniformly, since all past cylinders just compared
are disjoint with the stated separation. This proves the
different-group assertion. In the same group both old right
prefixes are exactly $w$, so the original ordered splices
give the other assertion.

Finally, an altered word at its own cut has weight
$\gg r^s u^{2s}$. Even when its continuation is applied to the
other prefix as specified, the weight is
$\gg r^s u^s (u')^s$ with the two corresponding scales.
All these bounds are $\gg r^{6s/5}$, which dominates $h$
by a power of $1/r$ since $\delta<2s/3$. All word lengths
are $O(L)$.
