# Exact algebraic lower reach of the verified four-word construction

After the independent full replay of [#127](../2026-12-25-revisable/independent-2026-12-25/README.md),
its exact rank and local substitutions realize the target by the two
literal arms for every height in the certified entry band
[4.3108304942849812423093012441874, 4.3135877463752564567163238235677].
The flag computation and accepted covers do not depend on a particular
target inside this band: the original above-background lower
threshold is used to compare the height guard and entry band, not to
generate the set of accepted rank/flag obligations.

The [rank-free maximum](../2026-12-25-unranked-four-guard/README.md) of
the noncentral height of any such four-path-avoiding rooted pair is
$$
B_* = \frac{8311159988035657-339714260\sqrt{10}}{1927537420105401}
=4.31180159050316831821968747397541338\ldots.
$$
This exact upper bound lies strictly within the entry band and below
the original proposed lower bound 4.31180159050316831821970.
Consequently,
$$
[B_*,4.312]\subset L_3\cap M_3.
$$
The already verified upper span and exact right attachment give
$[B_*,\alpha]\subset L\cap M$. This is an exact lower reach,
**not** a claim that $B_*$ is the left endpoint of the component.
The improvement over the original exact rational lower bound is
approximately $1.25260245866\cdot10^{-23}$, so the 18-place inward
registry and its figure do not change.

## Proof including the equality case

Let x be any entry height with x ≥ B*. The completed closure and
substitution argument gives actual infinite left and right arms with
central height x and all four state-aware path exclusions. The exact
relaxed height maximum applies at every other position, including
the fixed entry's other digit 3. This gives M membership, even at
equality x=B*.

For L, use the [literal-word reformulation and all-state padding
lemma](README.md): any growing prefix of either realized arm can be
extended by a short legal word to the all-2 state. Form blocks of
increasing copied left and right prefixes around the marked entry,
padding their outer ends into increasingly long all-2 separators.
The paired infinite padded arms belong to the relaxed rooted
language, so their noncentral heights are at most B*.

For any integer R, all sufficiently late blocks and separators
are long enough that every noncentral radius-R window lies in
one of these comparison pairs (possibly after reflection), or is
entirely 2. This follows simply from separation by more than 2R
digits and legality of outward padding. The two remote continued
fraction tails in the constructed sequence and comparison pair
then differ in height by a uniform bound tending to zero as
R tends to infinity, from the elementary continuant convergence
bound for digits at least 1. Thus the limsup along noncentral
positions is at most B*. Along the marked central digits the height
tends to x because the copied literal arms tend to the realized ones.
The limsup equals x even when x=B*. This avoids asking for a fixed
positive gap between the central height and the background at that
one endpoint.

No new table or finite replay is needed for this corollary: it uses
the independently verified full rank/substitution acceptance and
exact rooted-language maximum. The independent check below verifies
the exact endpoint comparisons using the already checked rational
enclosure, not a decimal approximation to the lower reach.

    python3 -BS research/2026-12-25-digit-four-guard/endpoint-check.py
