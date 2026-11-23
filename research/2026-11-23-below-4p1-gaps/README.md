# Three distinct gaps below 4.1

The following closed rational intervals are disjoint from the **full Markov spectrum** and hence also from the full Lagrange spectrum. They lie in three distinct maximal gaps of each spectrum. The listed bounds are inward rational bounds, **not** claims about the maximal endpoints. All lie below 4.1, outside Berstein's conjecture.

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

## Reproduction

From this directory, run:

```sh
node verify.cjs
python3 -B -S audit.py
```

The first replay uses exact integer cross products and direct backward continued fractions, without identifying reversals. The independent Python replay uses transfer matrices, outward rounding on a 10⁻¹⁸ grid, and checks one representative of each reversal pair. Both check all nine exclusions and all three separating brackets. Neither relies on floating point, search heuristics, generated masks, or the interval-cover verifier.

Base repository commit: `510379bcd6bc85128e530875a399e4c0db44acaf`. No change to the upstream source, conjecture registry, or overview figure.
