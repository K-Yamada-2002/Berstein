# Short-language exploration, December 4 (22:00 JST)
Research branch only. No new spectral interval, true spectral gap, Lean theorem, or change to the certified connected reach is claimed here. The release baseline is main `88a49d75da87a942aa981ceeb587b08df6ec27b0`: verified left reach 4.373476835167, not the actual left endpoint. The exact right endpoint is unchanged.

## Lower background caps from reversible pairs of six-digit words
Apply an exact hitting-set search to an actual violating bi-infinite word. A new finite forbidden word (or its reversal) can remove that specific violation only if it occurs as a factor. The code's finite witness window includes each eventual period and all splice factors of the considered length. Among surviving guards, rank by the number of legal 22-letter words and quotient size; there is no monotonic relation between this ranking and successful interval closure. The baseline six bans are `1313,21312,311131213,312131113,3131,131212131`. At cutoff 4.37345, 37 single reversible orbits were screened, yielding 13 safe background guards; the bounded two-orbit followup checked 396 distinct languages including those singles. The cutoffs are screens, not sharp caps.

| Alternative additions to baseline | Sharp background upper bound (approximately) | Legal 22-letter words | Overlay chart states |
| --- | ---: | ---: | ---: |
| `131212,212131` (A6) | 4.37021701414237740498 | 20,065,973,516 | 60 |
| `131113,311131` (B6) | 4.37021401194692790066 | 19,896,167,624 | 58 |
| `121213,312121` (C6) | 4.37181423706606586080 | 19,744,693,725 | 64 |
| `12121` (previous X5, for reference) | 4.37181423706606586080 | 19,077,638,389 | 60 |

A6 makes `131212131` redundant; B6 makes both `311131213` and `312131113` redundant; C6 makes `131212131` redundant. The exact cap records name periodic sides and radical expressions (A6: (3\sqrt{1980680190}/30551); B6: ((194+150\sqrt{23})/209)). The sharp-cap procedure bounds an arbitrary legal centered pair by the two extremal one-sided continuations: if their surrounding seam is legal, that cap is attained; if not, split a side or prune below an attained lower bound. Bounds in the heap are exact fractions; the point must pass the digit-limited sequence and full seam tests. The independent finite-window guard checks marked-root rivals and permissible L padding, which do not follow merely from a bulk cap.

The published R7 generator's overlay semantics were replayed independently. Proposed marked roots `11133/12132` and `11133/12133` pass the all-position/padding guard for A6 and B6 at 4.37025; C6 uses threshold 4.3719. A6 has exact **physical chart entries** for [4.37345, 4.37347684] and independently at [4.37025, 4.37045] with `11133/12121`. This means the rational coordinate bands and the physical root targets align **if** their successor rows close; no inclusion yet. Do not promote an entry check, mask preference, or exact isolated height into an interval.

## Two complementary rooted exclusions, not spectral gaps
With the previous Y5 guard (baseline plus `3121213,21212`), fixed roots `11133/12132` omit the maximal **rooted** interval
((4.37320926380367760956558214984554\ldots,4.37321533322273439654348980730792\ldots)).
A 13-node exact replay produces two eventually periodic extremal pairs; the bounded dyadic outer sum independently agrees at the displayed grid resolution. Switching only the right root to `12133` gives an explicit point of both spectra inside the hole:
((36104906-11865\sqrt2)/8252081\simeq4.37321523577900449926), with outward arms `1113333/121332` ending in constant 2. Radius-16 guards and padding apply to both roots at 4.37297521.

Conversely, fixed roots `11133/12133` have a relative gap
((4.37329062173814515836107228233049\ldots,4.37329094243053632930004989957794\ldots)) (19 nodes); root `12132` yields the constant-2 witness with arms `11133121/121321113`, ((1688712190-16736\sqrt2)/386136793), inside. X5 has the same first lower endpoint but a slightly higher first upper endpoint. These exclusions are tied to rooted template choices. Even the union of the two rooted models need not be an interval; two isolated crossing witnesses cannot establish that stronger proposition.

The directed exclusion scanner for the **full** spectrum restricts only the justified alphabet 1,2,3 below 4.4, only possible central digit 3 above 3.6, central height, and rival lower bounds. A maximum can be centered by compactness after shifting any maximizing sequence. It reproduced an older known exclusion and did not exclude the older adjacent witness. Complete scans without holes are only outer covers; runs hitting visit limits have no exclusion claim.

## Looser middle languages near 4.244
Let M4 be the four bans `1312,2131,1313,3131`. M6 adds two length-five bans `11131,13111`. M5 instead adds the single length-seven palindrome `1113111`. As shift spaces, avoid-`131` is strictly contained in M6, which is strictly contained in M5. Exact 22-letter language counts are 15,143,418,511; 15,966,313,519; 16,683,496,171 respectively. This is an example where one slightly longer extra ban preserves more freedom than two shorter bans without sacrificing the necessary cap for this target.

At a background center 3, if the first digits are not both 1, alternating CF order and the four restrictions give the mixed maximum from `(1323)^∞/(2313)^∞`, at (4\sqrt{10}/3). Indeed, when the greedy path would next choose a 1 after 13, the preceding 3 makes `3131`; the next legal digit is 2. The pair across the central 3 is legal. If both neighbors are 1, the four bans force both outward arms to start 11. In M6 their third digits are both at least 2, giving each tail ≤13/22 and total centered height ≤46/11. In M5 at least one third digit is at least 2, giving the simpler sufficient bound (3+13/22+9/14=326/77<4.244). Thus M6 has the same sharp background cap as `131`; M5 has sharp cap about 4.2309852110 by the separate exact tree. This is a statement about background centers, not the marked insertion. The near-mark and L-padding checks are separate.

More specifically, root `1111/1112` passes the guards at 4.2375 (M6) and 4.24 (M5). Each direct graph binds physical entries on [4.244,4.246]. The exact point from `11113/111213` with tails constantly 2 is also in [4.244,4.246] even under the earlier `131,12121` rule. None of these checks completes successor closure.

## Why plain one-dimensional thickness fails on the original short tails
For all finite roots in the seven listed `131`-based languages, a global extremal legal continuation passes through a node where digit 3 is selected, some digit 1 or 2 is an alternative, and digit 1 immediately after that selected 3 is forbidden. One exact suffix-state program and a separate finite-context enumeration check this for both extremal sequences. The endpoint-side bridge lies in the 3-child: in the local tail coordinate its endpoints are within [9/31,19/62], while the next child starts at or beyond 5/14. The upper bound on the bridge/gap ratio after every prefix Möbius map is
[
\frac{19/62-9/31}{5/14-19/62}\cdot\frac{1+5/14}{1+9/31}=589/1760<1.
]
The ratio ( (a-l)/(b-a)\cdot(1+rb)/(1+rl)) for ordered (l\le a<b) increases with (a) and (r=q_{n-1}/q_n\in[0,1]), and decreases with (l) and (b). The gap sits on the global extremal side, so the exterior bridge cannot be made larger by changing the presentation of the gaps. Therefore two such rooted tails cannot meet the usual thickness-product >1 condition, irrespective of root. The related `{13,31}`, `{13,31,33}`, and binary `{12121}` controls have analogous universal upper 154/171. This rules out this sufficient thickness argument on these full rooted sets, not the existence of intervals; choosing sub-Cantor sets or using ratio-specific successor covers is different.
