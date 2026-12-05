# Exact uniform guard floor for the released R7 profile

Put \(\beta=14\sqrt{53295}/739=4.373476835166521747\ldots\).
For the existing R7 actual root **11133 / 12132** (outward from a
marked 3), the supremum of the unmarked local heights over all
admissible configurations is exactly \(\beta\). Every individual
unmarked height of a rooted configuration is strictly smaller
than \(\beta\). This identifies the uniform guard floor of this
construction, **not** the left endpoint of the component containing
4.52.

The unchanged released R7 fixed witness graph realizes the marked
heights from 4.3734768351665 to 4.3734768351671 using geometry 2067,
ratio bin −3, atom 15. The exact physical entry was independently
replayed. Together with the existing connected R7 interval this proves
\[
[\beta,4.37363719]\subset L_3\cap M_3.
\]
The previous certified lower endpoint was 4.373476835167. The
difference is about \(4.78\cdot10^{-13}\). The rational figure
registry records 4.373476835166522, rounded upward from the exact
algebraic result. The exact right endpoint of the component is unchanged.

## The sharp guard

Use the fixed R7 reversal-invariant bans
**1313, 21312, 311131213, 312131113, 3131, 131212131, 3121213**.
As in #49, apply these bans separately in each arm. No condition is
imposed on a word that straddles the marked 3. A radius-20 finite audit
uses the unrestricted ternary interval \([1/4,4/5]\) for each unseen tail.

Take \(T=4.3734768351665<\beta\). All 40 near positions pass at
\(T\). Other 3s have the entire radius-20 window in one arm.
The bulk audit exhausts all its accepted leaves below \(T\) except
the following two pairs of length-20 outward prefixes:

    12121213111312121213 / 11131212121311131212
    11131212121311131212 / 12121213111312121213

The same two exceptions are found by an independent directed integer
audit that balances by depth rather than interval width.

For each exception take the continued-fraction maximizing legal
completion on each side. The preferred order alternates with position;
at the first difference, the preferred digit decides the strict
inequality irrespective of all later positive digits. Every legal
suffix has a legal outgoing choice, so a greedy comparison is valid
against any legal finite continuation, even one that need not extend
legally past a mark. The greedy completions are eventually periodic.
Exact quadratic arithmetic verifies that the two optimistic local
heights both equal \(\beta\).

For the outward tail, the actual continuation obeys the R7 bans,
so it is no greater than its greedy maximum. For the inward tail,
one must not assume the infinite continuation obeys those bans.
On the left of the mark it encounters **33** before the mark.
On the right it encounters **23121** before the mark (right root
read inward). Neither word occurs anywhere in either greedy
completion, including its initial part and periodic joins.
The first difference is thus *before* the mark, while the actual
digit is still legal in that arm. The inward tail is strictly
smaller than its greedy maximum. This is why the far-tail issue
does not occur in the sharpened bound.

Sharpness is approached by appending **(312121213111)∞** to the
right root after 16 copies of 2, and padding the left root with
all 2s. The finite joins are legal. At repeated copies of the
certified peak phase the heights converge to \(\beta\).

## Spectral realization and replay

The physical entry uses an adopted atom of exactly the same graph
and mask as the earlier result. All its infinite refinement and Markov
realization rules are unchanged. The sharper guard makes the mark
the maximum down to \(\beta\).

For the one-sided Lagrange realization use the unchanged checked R7
padding and increasingly separated copies of the marked blocks. At
the marks the height tends to the target. At bounded displacement
the limit is bounded by the rooted maximum. If the displacement
from every mark tends to infinity, any shifted limit obeys the bulk
R7 bans everywhere, including the checked seams, so its height is
at most \(\beta\). This suffices at target \(t=\beta\) as well:
no strict uniform slack below \(\beta\) is required for the limsup.

Run **bash research/2026-12-05-r7-sharp-floor/verify.sh** from a full
checkout. It verifies the pinned fixed graph with the earlier checker,
checks the two finite-window replays and the exceptional periodic
completions, and verifies the actual fixed entry. **--local-only**
skips the full successor replay. No Lean claim for the *sharpened*
guard is made here.
