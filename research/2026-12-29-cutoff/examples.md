# What happens at the four large gaps above 4.52

Let $(a_i,b_i)$ denote the [four gaps in width order](../2026-12-28-largest/README.md),
and write $c_i=(a_i+b_i)/2$. The known finite proof of those gaps
gives **both** sharp orders here, irrespective of $V$.
For all sufficiently large $Q$,

* $M[Q]\cap[a_1,c_1]=\{a_1\}$.
* For $i=2,3,4$ the lower half $M[Q]\cap[a_i,c_i]$ contains
  $[a_i,a_i+C_1/Q^2]$ and is contained in $[a_i,a_i+C_2/Q^2]$.
* For all four $i$ the upper half $M[Q]\cap[c_i,b_i]$ contains
  $[b_i-C_1/Q^2,b_i]$ and is contained in $[b_i-C_2/Q^2,b_i]$.

Here $0<C_1<C_2$ are independent of $Q$. They need not be
effective in the present argument. Indeed the
[radical expressions](../2026-12-28-largest/order.json)
give (2) only for the first left endpoint. The other seven
endpoints have explicit witnesses with a uniform strict gap
at every noncentral site. This proves the assertions by
[(3)](ties.md#uniform-room-for-the-other-constraints)
and [the lower half result](left.md), except for the upper
bounds on intrusion from the right.

For those bounds use the earlier
[finite exclusion](../2026-12-28-largest/README.md#excluding-the-interiors).
Suppose solved finite tests have $t\in[c_i,b_i]$ and $Q\to\infty$.
Then $t\to b_i$ by compactness, and any limiting stopped word
is a genuine witness centered at $b_i$. In particular for all
large $Q$ its fixed inner digits are among the earlier survivors.
Only rows given a **lower** bound in the exclusion can occur,
since the others do not support even the height $b_i$.

On each arm the [stopped digits](left.md#a-long-segment-from-any-finite-solution)
avoid all the factors used in that exclusion after deleting
a bounded number of final digits. Indeed each of the finitely
many factors forces a height strictly above the upper test
limit in the old four-digit bound. Sufficiently far from
the two ends, (5) and its local version give the necessary
strict contradiction for the stopped word extended by ones.
Keep the prescribed inner digits and remove at most the number
of vertices in the suffix graph in addition. By the usual
repeat argument the retained prefixes can now each continue
infinitely in the **relaxed** graph of the greedy calculation.
The resulting marked height is at least $b_i$ by the verified
row bound. Since the two retained continuants are $\gg Q$,
it differs from the original $t$ by $O(Q^{-2})$. This proves
the remaining upper bounds. No new enumeration of gap candidates
is involved.
