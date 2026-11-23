# Three distinct gaps below 4.1

The following closed rational intervals are disjoint from the **full Markov spectrum** and hence also from the full Lagrange spectrum. They lie in three distinct maximal gaps of each spectrum. This first table gives the original inward rational certificates. The exact maximal endpoints are given below. All lie below 4.1, outside Berstein's conjecture.

| Lower bound | Upper bound | Exhaustion depth on each side |
| --- | --- | ---: |
| 4.08053081193175 | 4.08053081218874 | 20 |
| 4.08062963332209 | 4.08062974594968 | 19 |
| 4.08062974642648 | 4.08062974668443 | 20 |

[Erazo–Matheus–Moreira, §1.2 and Proposition 5.1](https://arxiv.org/html/2611.27731v1#S1.SS2) prove a different gap containing 4.080495. In addition to recovering an inward subinterval of that gap, these scripts verify inward subintervals of the five numerical gaps listed in their §1.2:

| Numerical lead in §1.2 | Certified closed exclusion |
| --- | --- |
| 3.9453 | [3.94529455478969, 3.94530789355693] |
| 3.95155 | [3.95154841984035, 3.95155075743256] |
| 3.963358 | [3.96335649326316, 3.96336143131718] |
| 3.9703953 | [3.97038827074737, 3.97040439029243] |
| 4.0601 | [4.06009362498763, 4.06011737687346] |

The paper lists examples, not an exhaustive catalogue; this note makes no priority claim for the three further gaps.

## Proof

For a hypothetical Markov value in one of the closed target windows, digits are at most 4. Any 4 would have local height at least 4 + 2/5, since a continued fraction tail starting with digits at most 4 is at least 1/5. Thus the witness is ternary; every tail then lies in [1/4,4/5]. Recenter along positions approaching the supremum and take a convergent subsequence of shifts in the compact ternary shift. Continuity of the height function yields a witness with the same height attained at the marked center. Since the target is above 3.6, this center must be 3. No forbidden-word restrictions are assumed.

Start with the center word 3 and append one digit to each end in all nine ways. For every center at a 3, enclose its local height using the specified left and right tails and the universal tail bracket. Monotone fractional-linear maps give the enclosure by evaluating both endpoints. Discard a word only if the marked enclosure misses the closed target, or if an off-center lower bound strictly exceeds the smaller of the target ceiling and the marked upper bound. Any finite prefix of a hypothetical witness survives every round. Both replays exhaust every list.

## Separation of the gaps

The following finite cores, surrounded by infinitely many 1s, have Markov values in the indicated open brackets. The replays bound every 3 phase; all remaining digits give heights at most 3.6.

| Core | Strict bracket |
| --- | --- |
| `1113311213213213211` | (4.08051136239518, 4.08051136239521) |
| `2311213213211221331` | (4.08057606856241, 4.08057606856244) |
| outward arms `1233122111323111` and `2111132132111132` at 3 | (4.08062974601945, 4.08062974601947) |

For each control, repeat its finite core with progressively longer runs of 1s between copies. Every 3 phase converges to the corresponding local height of the all-1-tailed core, and the other phases remain at most 3.6. Thus the periodic maxima converge to the control. Since the Lagrange spectrum is closed and contains the Markov values of periodic words, the controls belong to both spectra. This separates the three exclusions from each other and from the gap in Proposition 5.1. The closest control is exactly (3993646330547531551 − 535881084√5)/978683825271076969.

## Maximal endpoints

Each row is $3+[0;u,\overline{p}]+[0;v,\overline{q}]$, with the arms read **outward** from the central 3. Entries in the height column are lower decimal truncations, not endpoints specified by decimals.

| End | Approximate height | `u / p` | `v / q` | Periodic seam |
| --- | --- | --- | --- | --- |
| 1 left | 4.08053081193170796177700844… | `123311231111 / 3313` | `21111332233 / 113231` | empty |
| 1 right | 4.08053081218878041307897015… | `123311231 / 111323` | `2111133223 / 323111` | `12` |
| 2 left | 4.08062963332203469989818765… | `123312212312 / 231113` | `21111321 / 3313` | empty |
| 2 right | 4.08062974594975367376346918… | `1233122 / 111323` | `21111321321 / 111323` | empty |
| 3 left | 4.08062974642641004832158891… | `123312211132 / 3313` | `21111321321111 / 3313` | empty |
| 3 right | 4.08062974668454187631580853… | `1233122 / 111323` | `211113213211112 / 1333` | empty |

The same attained-height reduction and prefix pruning prove the following closed rational bridges:

| Lower edge | Upper edge | Depth per side |
| --- | --- | ---: |
| 4.0805308119317079620 | 4.0805308121887804126 | 27 |
| 4.0806296333220347003 | 4.0806297459497536737 | 28 |
| 4.0806297464264100491 | 4.0806297466845418756 | 27 |

**Bridging exactly to the endpoints.** Around each proposed endpoint, use a closed rational comparison slice containing both the exact proposed endpoint and the adjacent rational bridge edge, strictly inside that slice. After 17 digits on each side, every possible maximizing word, up to reflection, has the two specified prefixes in the endpoint data. Reflection is tracked consistently by lexicographically ordering the two outward arms, an ordering already decided or tied at each shorter level. The exact arms extend those prefixes. Above a proposed left endpoint, at least one fractional tail must increase relative to its proposed tail; below a proposed right endpoint at least one tail must decrease. A changed outward arm has a first differing digit. Its direction is determined by parity. For each potentially improving first difference, a finite local 3-height exceeds the ceiling of the comparison slice, using the forced opposite prefix when near the center. Far out, 32 preceding digits suffice, and after that entire context is periodic only its phase and the parity matter. The checker examines a full parity-preserving cycle. Of 187 deviations, 186 are ruled out directly and one is partitioned exhaustively over at most two additional digits. Thus there is no value on the gap side within any slice. The slices and closed bridges cover the open gaps.

**Attaining the endpoints.** For each row take (82+12k) digits of each repeated period after its fixed prefix. Reflect the left arm, join at the marked 3, append the indicated separator to the right, and repeat the word in both directions. The extra length preserves both seam phases because the periods divide 12. Check all noncentral 3-windows of radius 29 at (k=0). Any such window in a longer word either crosses the fixed core or seam, where it is unchanged, or is entirely periodic. For the latter, 82 digits leave at least 24 wholly periodic window centers, containing every phase of both periods. No window can span an entire periodic section. The resulting 402 distinct windows bound every noncentral 3-height strictly below its corresponding endpoint; other digits give height at most 3.6. The marked heights converge to the claimed continued fractions, so for sufficiently large (k) they are the periodic maxima. Closedness of (L) and (L\subset M) put all six endpoints in both spectra. Hence these are the exact maximal open gaps of both spectra, still entirely below 4.1.

Replay the exact endpoint proof and two independent checks (the second uses both orientations and memory 37, the third uses cyclic indexing and a different terminal enclosure):

```sh
node maximal.cjs
node audit-maximal-exclusion.cjs
node audit-maximal-membership.cjs
```

## Exact endpoints of the five numerical leads

[Erazo–Matheus–Moreira, §1.2](https://arxiv.org/html/2611.27731v1#S1.SS2) provided the five numerical locations. For each, the two rows below are the **exact endpoints of the same maximal gap in the full Lagrange and Markov spectra**. The arms use `prefix / period` read outward at a marked 3, as above. The heights shown are truncated decimals. “Other max” is an offset from the marked 3 in the bi-infinite word, positive to the right.

| End | Approximate height | Left arm | Right arm | Periodic seam | Other max |
| --- | --- | --- | --- | --- | --- |
| 3.9453 left | 3.94529455478949628986244225… | `11212 / 21` | `2121 / 111333` | `31` | none |
| 3.9453 right | 3.94530789355712028246814906… | `1121211 / 23` | `21211 / 331113` | `2` | none |
| 3.95155 left | 3.95154841984004526719976044… | `112232 / 111333` | `212123112232 / 111333` | empty | 6 |
| 3.95155 right | 3.95155075743307496190275181… | `1122321231121 / 111333` | `2121231132112 / 23` | empty | none |
| 3.963358 left | 3.96335649326311069024336690… | `11211212 / 23` | `2111 / 111333` | empty | none |
| 3.963358 right | 3.96336143131775081148907727… | `1121121211321 / 111333` | `2111111 / 331113` | `3` | none |
| 3.9703953 left | 3.97038827074705113234585042… | `1231 / 12` | `31112113211321112311231121 / 111333` | `3` | none |
| 3.9703953 right | 3.97040439029278393240875097… | `12311231121 / 111333` | `31112 / 23` | empty | none |
| 4.0601 left | 4.06009362498727521670139009… | `13322 / 213331` | `322 / 213331` | empty | -2 |
| 4.0601 right | 4.06011737687370893210829082… | `1332311111323112311132211132 / 213331` | `322331332311111323112311132211132 / 213331` | empty | 5 |

**Exclusions.** The five original closed intervals in the table above serve as the bridges. They exhaust at depths 21, 18, 21, 21 and 19. The same attained-height reduction and signed first-deviation argument apply: the ten comparison slices force prefixes at depth 14, except the last at depth 20. The main replay checks 398 possible first deviations (two require enumerating at most two more digits on the deviating arm). Once the checked context is fully periodic, the period and parity make the list finite.

**Two peaks at the 4.0601 right endpoint.** The forced central block is `3 3223 3`; write $u,v$ for the outward fractional tails outside the block. For $F(t)=(17t+56)/(58t+191)$, the heights at the two marked 3s are $3+u+F(v)$ and $3+v+F(u)$. The map $F$ is decreasing with derivative greater than −1 on [0,1]. Thus their maximum is at least $3+w+F(w)$ for $w=\max(u,v)$, and $w+F(w)$ is increasing. The signed deviations give $u,v\ge u_0$ in the comparison slice, where $u_0$ is the fractional value of the left arm in the last row. The displayed symmetric word has $u=v=u_0$, attains the bound, and no other center exceeds it. This minimizes the joint height without assuming a hypothetical witness is symmetric.

**Attainment.** Use the indicated separators and append $70+6k$ period digits for periods of length 2 or 6, preserving the seam phases. The initial 70 digits leave at least 12 wholly periodic centers for every phase of each radius-29 window. All other 3-windows lie at a fixed junction. The checker bounds 578 distinct nonmaximizing 3-windows strictly below the endpoint. In the three tied cases, the infinite witness is reflection-symmetric about the midpoint of the two maxima, checked over both finite cores and one full common period beyond them. In the periodic approximants the heights at each marked maximum converge to the same endpoint; all other heights are bounded strictly below it. The periodic maxima then converge to the endpoint, proving membership in both spectra. Together with the exclusion bridges, this gives maximality. The already proved 4.080495 gap from the preprint and our three gaps near 4.0806 are separate.

Reproduce:
```sh
node literature-maximal.cjs
node audit-literature-exclusion.cjs
node audit-literature-membership.cjs
```

## Reproduction

From this directory, run:

```sh
node verify.cjs
python3 -B -S audit.py
```

The first replay uses exact integer cross products and direct backward continued fractions, without identifying reversals. The independent Python replay uses transfer matrices, outward rounding on a 10⁻¹⁸ grid, and checks one representative of each reversal pair. Both check all nine exclusions and all three separating brackets. Neither relies on floating point, search heuristics, generated masks, or the interval-cover verifier.

Base repository commit: `510379bcd6bc85128e530875a399e4c0db44acaf`. No change to the upstream source, conjecture registry, or overview figure.

## Exterior local dimension

[All 18 endpoints of the nine lower gaps have exterior local spectral dimension 1](local-dimension.md), including the separate 4.080495 gap of Erazo–Matheus–Moreira. This is not a statement about boundary dimension or interior.
