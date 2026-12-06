# Why the direct Newhouse product cannot prove the ternary result

Every non-singleton compact subset (K) of the continued fractions
with all partial quotients in ({1,2,3}) has Newhouse thickness
at most (21931/24725 < 0.887). In particular selecting arbitrary
sub-Cantor sets or fixing longer actual arms cannot make the
two-thickness product exceed 1. This is an obstruction to a
**sufficient criterion**, not an obstruction to an interval in a sum
or in either spectrum.

Let (w) be the longest common prefix of the points of (K), and
remove that prefix. At the first branching choose the largest and
second-largest next digits (d>e) that actually occur in (K).
The (d)-child lies at the outer edge, adjacent to the (e)-child.
Every ternary tail is in [1/4,4/5], hence in
([m,M]=[5/19,19/24]) by one further substitution. Define
[
 a=rac1{d+M},quad b=rac1{d+m},quad c=rac1{e+M}.
]
The outer child is contained in ([a,b]), the next child lies in
([c,infty)), and (b<c) in all three cases. The intervening
actual gap is at least (c-b).

For the standard definition of thickness see McDonald and Taylor,
[Finite point configurations in products of thick Cantor sets](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/finite-point-configurations-in-products-of-thick-cantor-sets-and-a-robust-nonlinear-newhouse-gap-lemma/D316FC415E5F0C1A321BC84C78DDB479),
Definition 1.2. The bridge at the gap endpoint adjacent to the
outermost child stops no later than the outer boundary of (K).
It cannot be longer than the image of ([a,b]), whatever the other
gaps or their ordering. Under the prefix map (phi_w), absolute
lengths cover either parity. The ratio of the width bound to the
gap lower bound is
[
 rac{|phi_w(b)-phi_w(a)|}{|phi_w(c)-phi_w(b)|}
 = rac{b-a}{c-b}rac{1+r c}{1+r a},
 qquad 0le r=q_{|w|-1}/q_{|w|}le 1.
]
For the empty prefix take (r=0). The factor is increasing in (r).
The upper bounds at (r=1) are:

| (d,e) | Bound |
| --- | --- |
| (3,2) | (21931/24725) |
| (3,1) | (16147/77165) |
| (2,1) | (16147/19565) |

Thus every product of the two ternary arm thicknesses is at most
(480968761/611325625<1). This assertion includes full `131`
cylinders, O6, and their arbitrarily chosen perfect sub-Cantor sets.
It also holds after independent translations or reflections. If one
allows a further nonlinear coordinate change not corresponding to a
continued-fraction prefix, the displayed bound need not apply; doing
so also changes the projection whose image needs to be an interval.

This gives a concrete reason that the elementary Newhouse product
test cannot stand in for the normalized successor covers in these
ternary constructions. It is compatible with existing verified
ternary intervals, with the dense finite point nets in this draft
and with their local dimension 1. It does not exclude more refined
Hall splitting, recurrent relative configurations, or intervals in the
sum of these very same thin sets.
