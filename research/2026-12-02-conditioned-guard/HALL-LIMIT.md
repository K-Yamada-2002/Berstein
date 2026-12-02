# A real limitation of the elementary thickness test for digits 1, 2, 3

This is **not** a limitation of the successor-cover method. It explains
why merely tuning forbidden words cannot make the usual Newhouse
sufficient criterion `thickness(K) thickness(K') > 1` work for two
continued-fraction tails with this alphabet.

Let K be any nontrivial Cantor subset of `{[0;a1,a2,...] : a_i=1,2,3}`.
The invariant tail interval `J=[5/19,19/24]` satisfies
`f_i(J)⊆J` for `f_i(x)=1/(i+x)`. Write
`l_i=1/(i+19/24), u_i=1/(i+5/19)`.
The three closed `[l_i,u_i]` are disjoint (ordered 3,2,1).
Let w be the longest common prefix of K, and d∈{2,3} the largest
digit at its first branching. The entire d-child of K is at an end
of the convex hull of K. Its hull is contained in `f_w([l_d,u_d])`.
Its adjacent gap is at least the distance from `f_w(u_d)` to
`f_w(l_(d−1))`, also when the actual next largest digit is < d−1.
Its bridge on the outside cannot be longer than that d-child hull
in any gap presentation, because there is no point of K beyond it.

Write f_w as a unimodular map with bottom row (c,e) and r=c/e∈[0,1].
For p<q, the absolute distance between images is
`(q−p)/((cp+e)(cq+e))`. Consequently the outside bridge/gap ratio
is at most
`(u_d−l_d)/(l_(d−1)−u_d) * (1+r*l_(d−1))/(1+r*l_d)`.
The last factor increases with r. At r=1, the exact rational
bounds are 16147/19565 for d=2 and 21931/24725 for d=3. Both are
strictly below 1. Thus `thickness(K)≤21931/24725<1` for the
standard Newhouse notion, regardless of any extra words excluded
or any fixed common prefix. The same obstruction applies to the
corresponding immediate-digit interval dissection.

The result does NOT imply the arithmetic sum lacks intervals:
small thickness is not a necessary condition for lack of intervals.
A pair of pieces may cover a particular range even when the simple
global thickness test fails. The experiment's exact state-dependent
successor covers expressly do not require this thickness criterion.
The argument is only about tails that remain in digits {1,2,3}.
