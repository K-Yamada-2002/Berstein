# Exact characterization of the centered 4.1 witnesses

The [initial chart argument](exact-fiber.md) gives dimension bounds for exact witnesses and supplies the matrix, contraction and weighting arguments used here. This refinement gives a **complete finite characterization**, with no forbidden-word assumptions on the resulting characterization. It implies

- In any two-sided word with maximum 4.1 attained at 0, every other position has height **< 4.099131**. In particular, that word has only one maximum. This says nothing about a Markov witness whose supremum is not attained.
- If D is the real set of left-tail values in those centered witnesses, then **117/500 ≤ dim_H D ≤ upper box dimension of D ≤ 1/4**.
- Even mixing left and right tails from arbitrary different centered exact witnesses cannot alone fill an interval. The set of all resulting central heights is contained in 4.1 + (D−D), of upper box dimension at most 1/2. This does **not** rule out an interval in either spectrum; it says that constructions using only splices of exact witnesses cannot produce it.

## Finite classification

Use the balanced Möbius chart starting from empty prefixes, as in the initial argument. This time start with the 39 words in necessary-complete.json. For each word, fixed digits force some 3 to have height strictly above 4.1, verified by the outward rational bounds in J. Thus every required word is forbidden in any exact Markov witness. Some were found by looking for local competitors in the first exact chart, not by changing the target height or treating an upper estimate as a necessary ban.

The exact chart has 1,210 states, of which 936 can continue indefinitely after sink removal. Both characteristic functions of viable cylinders are sound, as above. At each retained state, the matrix entries have absolute value at most 30 and its determinant has absolute value 100. The denominator comparison for a feasible pair makes the two committed word lengths grow on every infinite path. Thus every live path gives exact equality of the two-arm sum; off-center peaks are the only remaining condition.

For competitors whose centered radius-seven window does not meet the marked center, project the chart graph onto each one-sided digit stream. Edges emitting to the other side are epsilon transitions (consume no digit on this side). From all live states as possible starting states, enumerate the length-15 factors with center 3. With both remaining tails in J, all 1,605 factors per side have height below 4.099131. Local height is invariant under reversal, so the same checks apply to factors on a left arm read in outward order.

For the remaining competitors, traverse the chart from its initial state, stopping a path the first time both arms have emitted at least 14 digits. Those prefixes are enough to check radius-seven windows around every position at distance 1 through 7 from the marked central 3. The stopping prefixes partition the paths. There are 206 such chart paths: in four of them, at least one window has lower bound above 4.1, and in all remaining 202, every competitor bound is strictly below 4.099131. Ignore digits 1 and 2, already bounded by 3.6. Thus keeping exactly those 202 stopping prefixes (including their chart entry states) and following arbitrary infinite chart paths from them is a necessary and sufficient prescription. There is no unresolved boundary case in the local test.

This supplies all centered witnesses, not just the W8/W9 fixed-core examples. It does not assert that every sequence obeying the 39 forbidden words is an exact witness; the chart equality and the finite initial selection are both part of the description.

## Dimension and obstruction

The states reachable from the 127 different entry states after the accepted prefixes give an 875-state graph. In the derivative and separation arguments of the initial proof, use 24-edge blocks here. The integer tests bound the maximum row sum of upper weights for exponent 1/4 over 32-block chains by about 0.855, strictly below 1; the minimum row sum of lower weights for 117/500 is about 2.253, strictly above 1. A finite prefix changes only the constants, so the lower mass-distribution argument applies to an accepted entry state, and the upper estimate applies to the finite union of all accepted prefixes.

For the upper **box** estimate, let the nominal diameter of a grouped path (32 blocks per group) be the product of its factors r_min(J), times a fixed constant. Stop each path at the first group below diameter epsilon. The product times the constant is at least a fixed positive multiple of epsilon at each stop, because there are finitely many different group factors, all positive. The sum of the products to power 1/4 on this cut is bounded uniformly: each parent weight bounds the sum of its children's weights by the per-state row inequality. Each stopped path covers a real set of diameter at most epsilon. The stopped count is therefore O(epsilon^(-1/4)); this proves the upper box bound. Covering D×D by products of these covers and applying the Lipschitz difference map gives the claimed upper bound 1/2 for D−D.

## Replay

From this directory, run:

    python3 verify-complete.py
    node matched-chart.mjs necessary-complete.json empty

The Python checker independently reconstructs the chart and the two local tests. Its optional --classification-only skips the integer pressure checks. Neither this nor the weaker verifier is a Lean formalization. These are exact results at the single height 4.1, not a new spectrum gap or interval.
