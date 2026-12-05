# A directional forbidden word below the current left edge

Research only unless an independently accepted fixed mask is supplied separately. The last certified reach is 4.373476835167. This note is about changing the symbolic construction, not simply increasing a cutoff.

## Why the R7 guard is a real bottleneck of that language

In the seven-extra-digit construction the exact largest bulk local height is

\[
\frac{14\sqrt{53295}}{739} = 4.373476835166522\ldots .
\]

This is within less than \(5\cdot 10^{-13}\) of the published rational left reach. The two extremal completions are related by reversing the periodic itinerary `312121213111`. See `bulk-peak.py`, the R7 extremum output and `periodic-exact.py` for the finite search and exact quadratic calculation. At each arm's next continued-fraction digit, the alternate order fixes the extremal choice if the reached suffix has any infinite continuation. A product of two independently extremal arms is only an upper bound until the finitely many crossing bans are checked. If they fail, split the shorter arm, retaining all admissible continuations. After both arms have the longest ban length of known digits, all crossing bans are completely decided. The enclosures are exact rationals; the surviving ties give the same quadratic number.

The fixed R7 table itself still gives marked-height realizations below that number: the separate physical-entry receipt uses unchanged released bits on [4.373470, 4.373475]. That is **not** an inclusion in either spectrum. The background period can be grafted after any finite prescribed legal arm using the existing suffix pads and a block of 2s. At repeated copies of the phase carrying the bulk maximum, the local value converges to the periodic bulk value. An explicit rational finite witness in `bulk-graft-control.py` crosses 4.373476835166 at shift 71. Thus fixing more finite digits in the R7 root cannot by itself lower a universal all-continuations bound below the bulk maximum. This does not exclude selecting only some continuations or changing how heights are realized.

## One forbidden direction rather than two

Write the two arms in outward order from the marked 3. Keep the six old symmetric bans but forbid `131113` only in the actual chronological order. In the two outward arms this means:

- on the right, forbid `131113` but not automatically `311131`;
- on the left, forbid `311131` but not automatically `131113`.

The local height is unchanged. Independent all-position finite-window bounds pass at 4.372 for both marked roots `11133 / 12132` and `11133 / 12133`. Unknown infinite continuations use the unrestricted ternary interval [1/4, 4/5] even if a far tail could eventually cross the mark. Both the Fraction width split and the directed integer balanced split use the window in chronological order for bans, applying them separately before and after the marked position.

The bulk cap alone is (1159−43√10)/234 ≈ 4.371889147917776. Its left and right extremal arms are `1113231(3231)^∞` and `1212132(3132)^∞`. The same cap holds for the reversed language by reflection. This sharp bulk cap is auxiliary; the actual replay uses the weaker rational 4.372 at all noncentral positions. The legal language is genuinely larger than imposing both orientations: the finite padded block `22222222223111312222222222` is allowed forward and not when reversed.

The search graph retains exactly the same original numerical anchors, bands and ratio grid. Take two suffix products over the six-phrase atlas and assemble a block-diagonal transition array. The left and right transitions separately keep the correct orientation. In the 118-state square verifier input only the 54×64 rectangle can be adopted; everything else is zero. Its 18,372 left and 21,614 right transitions have a separate input audit. The compressed adaptive table is never used as a release verifier: expand its immutable fixed result to the ordinary square bitmap, then run the existing independent C++ checker.

For the Lagrange construction the end of one centered block is described by the chronological right-language suffix; the beginning of the next is the reversal of a left-language suffix. Select the two appropriate pads in their own languages, put nine 2s between them, and reverse the second pad. Since no forbidden word is longer than the separator, no violation can see both sides of the separator at once. Exact seam replays check all ordered suffix pairs and independent finite contexts. Along marks the local values converge to the target. Other positions at bounded offsets converge to the corresponding no-larger local values; positions at diverging offsets have safe oriented finite neighborhoods crossing at most a verified splice. Both are covered by the same unrestricted finite-window estimates. None of this supplies the missing successor receipt.

## Compare shorter single blockers

The exact periodic witness filter and full survivors are in the short-single census. The word must occur in every above-threshold witness; for a symmetric source language it must also occur in every reflected witness. For the fixed root and only one additional word of length ≤5, this reduces 363 initially possible words to 56 candidates for the six-word base and 37 for R7. Only remaining words are tested for bulk and near-root bounds. In particular, one directed `12131` over R7 yields a new guarded model with bulk cap ≈4.373342664 and keeps more legitimate short strings than several two-orientation restrictions. Whether it can cover an interval is a separate question. Counts of length-22 words are a useful control, not a claim about interval width or entropy ordering.

The related near-4.1 test with one extra word of length ≤4 over `131,313` and fixed binary starting arms allows only `3` as a guard at 4.099999 in this test, giving the one-mark, binary-arm model. Near 4.245891 no single such addition over `1313,3131` works with the existing deeper physical root, and deleting any one old M5 word raises a certified background witness above the target. These are model-specific results, not spectrum gaps.
