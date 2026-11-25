# The centered witness fiber at 4.1

Let D be the set of values of the left continued-fraction tail of a two-sided word whose local height at 0 is 41/10 and whose local heights are all at most 41/10. Then **11/50 ≤ dim_H D ≤ 13/50**. The lower bound uses the third root below; the upper bound applies to all centered witnesses. This measures the witnesses of one value, not the dimension of either spectrum. No interval near 4.1 was established.

## The third root, with fewer restrictions

Use outward arms A = 12123121231211 and B = 2123313312111 with center 3. Enforce bans only on occurrences touching the variable continuation on each arm, allowing two internal occurrences of 23121 in A. Drop 23122/22132 from the ten-word grammar to obtain W8; then replace 323 with 21323/32312 to obtain W9. W9 is the earlier nine-word language but used here with an exceptional fixed core. W8 is contained in W9 as a language.

Let J = [0.2637,0.7914]. It is invariant under all three maps h_d(x) = 1/(d+x); all ternary tails belong to J by contraction. Substituting its endpoints bounds the height at the six other 3s in the fixed core below 4.094951. For all legal radius-five windows centered at 3 the upper bound is below 4.099553 in both grammars (19,160 legal windows under W8 and 29,703 under W9). A window centered outside the core meets at most five digits of a fixed arm, whose final five digits contain no ban. Digits 1 and 2 have height <3.6. Thus any center height in [4.0999999,4.1000001] produced by this sum is in M₃.

For L₃, cap outward truncations of the two tails by words of length at most three leading to suffix context 22; this is checked for every context. The context 22 loops on 2 and the bans are closed under reversal. Concatenate increasingly long capped copies with at least five 2s in the separators, and with 2s before the first copy. The other peaks remain uniformly below the target, while the marked center heights converge to it by contraction. This is a direct ternary Lagrange construction and uses no unrestricted interior theorem.

The table gives newly admitted individual points, with all 2s appended on both arms. The W8 point is in the earlier ten-ban exclusion for this root; the W9 point is in the eight-ban exclusion. This does not fill either band.

| Grammar | Left outward prefix | Right outward prefix | Height |
| --- | --- | --- | --- |
| W8 | 12123121231211221231 | 21233133121111133133 | 4.10000000019779846545… |
| W9 | 1212312123121121213311323 | 212331331211112211233133 | 4.09999999982064519463… |

The explicit-point verifier checks both new memberships, old-grammar violations, the square-root bracket for the constant-2 tails and all competitor peaks. The original exclusions are for this restricted root, not gaps in either spectrum.

## The chart at the exact height

A digit at least five cannot occur; with digits at most four, a 4 gives a height exceeding 4+2/5. Thus witnesses at 4.1 are ternary. The center is 3 since 1 or 2 cannot attain that height. The outward tails sum to 11/10.

A chart state holds two proper-prefix suffix contexts and an integer projective matrix G relating the unknown tails. If P and Q are the two committed prefixes, G represents M_Q⁻¹ T M_P, where T = [−10,11;0,10] represents x ↦ 11/10 − x. We use the adjugate and canonical signed normalization; multiplying by unimodular digit matrices preserves primitive content. The determinant has absolute value 100. Appending d on the left updates G to G h_d; on the right it updates G to h_d⁻¹ G. For each state prune only if no x in the left tail hull maps to the right tail hull. Test by cutting at the pole and the inverse images of the right limits, all rational. Both replayed charts have a connected feasible domain at every retained state. At its midpoint x, split left if |G′(x)| ≥ 1, otherwise split right. Include all legal digits on the chosen side, so this policy discards no witnesses.

The hulls here are outer. After removing dead suffix states, obtain greedy extremal prefixes using the disjoint, ordered first-digit maps and alternating orientation. Substitution of J's endpoints after 48 greedy digits encloses each extremal value. The JavaScript compiler tests the feasible domain using signed affine inequalities. The independent Python verifier partitions at inverse endpoints and tests each piece.

For the upper bound, start with two empty prefixes. The 25 words in necessary-9.json are required bans in any witness: each specifies a 3 whose two lower tail bounds already give height >4.1. The replay checks this for each word. Every witness follows the chart, but we do not claim a converse for this upper chart.

For the lower bound use the fixed A and B and W9. The two finite charts close; removing sinks leaves 787 and 335 live states respectively. Every infinite live path of the W9 chart is realized. Indeed, at a feasible pair x,y with y=G(x) put D_P(x)=c_P x+d_P for the denominator of M_P at x. The matrix identity implies
\[
|c_G x+d_G|=10D_P(x)/D_Q(y),\quad |-c_Gy+a_G|\,|c_Gx+d_G|=100.
\]
All chart entries are at most 30 in absolute value, so both factors are bounded above and away from zero on feasible pairs in J². Thus D_P and D_Q are uniformly comparable. At every finite step a feasible pair exists in the outer hull. Since one digit is appended per step and continuants grow at least at the Fibonacci rate, both prefix lengths must tend to infinity. Their legal tails converge, and the local equation passes to the limit. The noncentral estimates then give a genuine witness.

## Dimension certificates

Group edges into blocks of length 16, with appended outward words u,v per block. Let r_a(u,v) = 1/(D_u(a)D_v(a)). The projected left diameter of any matching path cylinder is at most the minimum of the two arm widths because left plus right is fixed. By the geometric mean bound and the derivative formula D_w(x)⁻², it is at most a constant times the product of r_min(J) over its blocks. All intermediate inputs stay in J. The **maximum** row sum over 32-block chains with rational upper weights for r_min(J)^(13/50) is <1 (about 0.202). Iterate this bound to prove the dimension upper bound.

For lower separation, at the first differing edge on two paths the policy splits the same side. Distinct digits have a uniformly positive cylinder gap in J. The physical difference at the common prefix is at least a constant times D_P(max J)⁻² or D_Q(max J)⁻², according to the side. Since the tails sum to a constant, either side measures the same difference. Denominator comparability, and bounded variation of each denominator over J, lower-bound this by a positive constant times 1/(D_P(max J)D_Q(max J)). The chain rule then lower-bounds it by a constant times the product of r_max(J) over all shared blocks, absorbing fewer than 16 extra edges into the constant. Thus the projection into real left tails does not contract distances by more than a constant relative to the path ultrametric given by these products.

The **minimum** row sum over 32-block chains with rational lower weights for r_max(J)^(11/50) exceeds 1 (about 4.054). At each live state give a 32-block chain probability proportional to its weight. Its cylinder mass is bounded above by the corresponding product of the block factors to power 11/50. The incomplete final group costs at most a uniform constant since there are finitely many factors. Balls are cylinders in the path ultrametric, so the mass distribution bound yields dimension at least 11/50. The replay verifies all the power comparisons and the final integer inequalities, not their displayed approximations.

## Reproduce

From this directory:

    node eight-ban.cjs
    node verify-third-root.cjs
    python3 verify-fiber.py
    python3 verify-fiber.py --negative-control
    node matched-chart.mjs 9 long
    node matched-chart.mjs necessary-9.json empty

The negative control removes required bans and fails to establish the upper bound. To regenerate necessary-9.json use: node necessary-words.mjs 9. The checker is not Lean formalization, and this is not a covering proof for nearby heights.
