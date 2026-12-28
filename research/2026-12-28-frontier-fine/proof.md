# Proof of finite proximity and a stronger finite-denominator barrier

## 1. Exact finite approximation

Use the [geometric finite-chain theorem](../2026-12-28-mesh/proof.md), with one-ban entrance menu and safety graph (ban 131 after each entry), validated by the existing independently reviewed audit.py. The newly regenerated data file has the same geometry scheme with inverse B=200000000000001 and the exact target window W. Its receipt shows consecutive projections reaching the outward-rounded endpoint, with no incomplete window or cap timeout. The geometric theorem supplies, for every real t∈W, an actual pair of infinite fractional arms with marked 3 and central height t0, |t−t0|≤1/B. The noncentral-height argument is identical to the already verified one-language argument: the actual t0 exceeds the absolute outer ceiling H=165907/39346, and exceptional competitor comparisons are strict. Its Markov height equals t0. The [finite-padded support theorem](../../theory/verified/2026-12-28-component-refinement/mesh-support.md) applies because every such witness has the same finite entrance exception and legal suffix continuations to infinite 2 padding. Thus t0∈S, not only L∩M. No new infinite descent or fixed closed table is assumed. At the midpoint of a complementary open interval contained in W the distance to the closed set S (or L or M) is at least half its width; hence the stated width bound. Similarly the interior of any open plateau is disjoint from S, giving the plateau-width bound.

## 2. Circle criterion for arbitrary denominator

We give the needed arithmetic characterization, adapted from the owner's circle criterion (PR #152, research/2026-12-28-forms/criterion.md) without relying on its separate meshes. Let t>4 and

    F_{t,z}(p,q)=(p-qz)^2−(t²/4)q².

For center a0 and fractional arms x (right), y (left) with height t0=a0+x+y choose z=x−t0/2. Then F_{t0,z}(p,q)=(p−qx)(p−q(x−t0)). The roots are x and −a0−y. Along the right arm the convergent p/q of x given by a prefix immediately *before* a position j≥1 (empty prefix allowed, 0/1) satisfies |F_{t0,z}(p,q)|=t0/h_j. Indeed move the cut through those digits by the maps u↦1/u−a_j. The resulting transformed roots have difference the corresponding Perron height, while the product of their two linear denominators is |F_{t0,z}(p,q)| by the unimodular convergent recurrence. The difference transformation rule gives the claimed ratio. Reflection yields the same formula along the left arm by replacing the numerator with −p−a0q (and z by y−t0/2); the denominator is unchanged.

Conversely, for a reduced pair p,q and |F_{t0,z}(p,q)|≤11/10, its distance to the nearer root is at most

    (11/10)/[q² (sqrt(T0)+sqrt(T0−11/(10q²)))],  T0=t0²/4.

For t0>4 the denominator in parentheses exceeds 2+1.7>2.2, so the distance is strictly below 1/(2q²). Legendre's convergent criterion then forces p/q to be a convergent of x or the reflected rational −p/q−a0 to be a convergent of y. Thus all such small form values correspond to actual noncentral heights, with q the continuant of the finite word outward before the rival position. Nonreduced pairs are covered by homogeneity.

For actual t∈M choose a bilateral word attaining its maximal height at the center (bounded-alphabet compactness after translating positions approaching the supremum). The above relation and Legendre estimate give some z with |F|≥1 for every p,q. Conversely if for every finite denominator cutoff some z modulo 1 survives |F|≥1, compactness and nesting of these closed sets on the circle give one z surviving all cutoffs. The two roots are irrational (otherwise a rational root gives value 0). Choose a lift such that x=z+t/2∈(0,1), and write t−x=a0+y with integer a0≥3 and 0<y<1. The two CF arms and the center a0 yield a bilateral word of marked height t. The convergent relation forces every other height ≤t. This proves t∈M. For each p/q, forbidden z positions are the open intervals with endpoints p/q ± sqrt(t²/4±1/q²), paired according to sign; the open intervals are exactly |F|<1. By compactness t∉M is equivalent to being covered by finitely many of these open intervals. This is the true exclusion test, not attained here.

## 3. Apply the finer mesh to the low form values

Use t0 approximating t from §1 and choose z=x−t0/2. Put e=1/B and δ=4.312e/2. Since 4<t0,t<4.312,

    |F_{t,z}(p,q)−F_{t0,z}(p,q)| < q² δ.

For q≤1,430,000 the exact bound computed in check.py gives .1−q²δ>1/10000. Thus if |F_{t0,z}|>1.1 the required margin holds without using convergents. Otherwise p/q corresponds to an actual competitor by the preceding Legendre argument. For any ordinary competitor of height h≤H=165907/39346, the excess after changing the discriminant is bounded below by (4.31−e)/H−1−QMAX²δ. The exact checker proves this is >1/10000.

The remaining competitors are among the finitely many original entrance digits. The existing exact independent mesh audit establishes the following for every one of them not already bounded by H. Write the appropriate outward stem as v 3 u, let X be the whole opposite fractional arm and Y the outward fraction beyond the rival 3, and let [[a,b],[c,d]] be the fractional map matrix for v. The positive gap certified by the audit is

    (b−c)/d+X−Y ≥ g =1865929/2574550770.

Indeed audit.py enumerates all permitted finite futures of length R beyond each entry, bounds both tails by exact rational hulls, skips only ordinary-height or directly bounded competitors, then records the minimum of this gap. Its reconstructed output equals the verified one.json guard. The ratio formula follows by expressing the center height via F_v F_3(Y) and the opposite arm X, and the rival via F_{rev(v)} F_3(X) and the opposite arm Y, using the transpose of the fractional map matrix for reversal. The same numerator occurs after clearing denominators, giving

    (t0−h)/t0 = (b−c+d(X−Y))/(b+d(3+X)).

Here b/d≤1 and X≤4/5, so this relative difference is at least g/4.8. The convergent denominator for this rival is exactly d. Independently enumerating all 109 stem positions with digit 3 gives the maximum d=41475, not QMAX. Therefore even after changing t0 to t the excess for this competitor is at least

    1/(1−g/4.8)−1−41475²δ > 1/10000.

This is why the large uniform denominator bound does not have to pay the full QMAX² penalty at the exceptional competitors. All inequalities are strict verified fractions in receipt.json; the bulk excess is about .00010248, exceptional excess about .00013247, and the far-value excess about .07795598. The result applies to reduced pairs, hence to all pairs.

For the arc statement, suppose |z'−z|≤10^-18 and at z' a pair has |F_{t,z'}(p,q)|≤1+1/20000. Then |p/q−z'|<99/40 because t<4.312. Changing back to z alters this form value by at most 5q²·10^-18≤5QMAX²·10^-18<1/20000 by the checked rational bounds. This contradicts the strict result at z. Any lift differing by an integer can be absorbed in p, so the same assertion holds on the circle. Thus no cover by denominators ≤1,430,000 can exclude any t from M in W; actual membership would require the infinite-cutoff criterion, which is not established.

## 4. Independence and controls

The one-ban mesh audit and chain code were already reviewed and merged. This package regenerates the exact source input bytes via the main generator plus its independent arithmetic audit, verifies all source pins, and replays a new parameter/precision window. The first fresh GCC projection was run from the owner source after checking that main's mesh code is unchanged. The final driver reconstructs that same input independently from main without importing any owner's unverified files; it checks the raw receipt hash and boundary/count metadata as well as all exact arithmetic margins. Mutations of the lower endpoint, reaching value and step count are each rejected. A fresh rebuild from main with GCC UBSAN completed successfully with the same raw receipt byte for byte, including every frontier count. The original full form-barrier proof (with the separate tri/extra meshes) is not used. This new result only concerns W.
