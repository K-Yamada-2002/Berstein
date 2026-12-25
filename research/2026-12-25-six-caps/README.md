# Higher-cap complete six-local classifications and an unchanged-cap extension of F4

2026-12-25 JST; base main `688bf3a709898625e204203ef38fb0f0be33118f`.
No upstream modification. This is a theorem about background languages,
**not a new spectral interval, global gap, or closed cover**.

Let S6 = {131113,1312,1313,2131,311131,3131}, and
F4 = {1312,1313,2131,3131}. For a finite forbidden list F, X(F) is the
bi-infinite ternary shift avoiding those words. B(X) denotes its maximum
central Perron height (also the maximum at any position by shift invariance).
Consider all reversal-symmetric SFTs Y containing X(S6), described by
forbidden words of length at most 6. No restriction to X(F4) is imposed.

## Result

At each threshold below, the actual-language maximal Y with B(Y) strictly
below that threshold are exactly those in the table. The proof also
covers B(Y) ≤ threshold and excludes equality.

| threshold | maximal language | actual length-6 words | minimal bans | exact maximum |
|---|---|---:|---:|---|
| 4.28 | C | 667 | 11 | (1910−101√10)/372 |
| 4.285 | A | 669 | 9 | √165/3 |
| 4.289 | A | 669 | 9 | √165/3 |
| 4.289 | B | 663 | 9 | (10820−372√10)/2249 |

A and B are incomparable at threshold 4.289. In particular **A is a
strict enlargement of the old F4 background at exactly the same maximum
√165/3 ≈ 4.281744192888376**. It adds 18 actually bi-extendible six-digit
words, removes none, and has only 9 minimal bans of maximum length 6.
This improves the candidate background for closed-cover searches above
4.281744…, while still leaving the closure problem separate. B extends
F4 by 12 six-words at a higher cap 4.28796474451639. C adds 18 but removes
2 six-words relative to F4; its cap is 4.2758332159220265. All actual
words, actual-language containments, winners and rational brackets are
recorded in the audit JSONs.

    C: 111312 12131 131113 13121 1313 211312 213111 213112 21312 311131 3131
    A: 111312 12131 13121 1313 211312 213111 213112 21312 3131
    B: 111312 12131 13121 13122 1313 213111 21312 22131 3131

F4 has 651 actual six-words and is included in the two higher-cap
maximal languages. Every six-word in each listed syntactic grammar is
actually bi-extendible, as checked by raw graph pruning. Old S6 has 649.
At threshold 4.28 no ≤5-local safe language containing S6 is possible:
the actual length-5 language of S6 equals F4 and F4 has cap above 4.28.
No such impossibility is asserted for the higher thresholds.

## Proof and reproduction

The discovery code is the already reviewed `classify6.py` from
`research/2026-12-24-six-global`. The number of candidate six-word
reflection orbits is 19. The universally impossible subwords 1313 and
3131 have a strict finite-cylinder lower bound exceeding all three
caps. Every six-local SFT containing S6 is exactly determined by
which of these 19 actual word orbits it omits. First ban finite words
with a strict lower-height bound using the universal residual interval
[1/4,4/5]. For each further unsafe mask, find an actual bi-infinite
periodic-tail witness whose height exceeds the cap. Every safe
super-mask necessarily bans an orbit occurring in that witness.
Recursively branch on all these possible orbit bans. The finite
increasing-mask recursion yields all safe possibilities up to
supersets of the minimal safe masks.

The independent `audit.py` does not use the discovery integer DP or its
automaton. It recomputes all actual six-words by pruning the literal
de Bruijn graph; verifies every periodic-tail witness, its legal words
and rational height; replays exhaustive branching; and compares all
minimal safe masks by inclusion of actual six-words. For the safety
side it explicitly takes the alternating-lexicographic extremal tails
on the forward and reverse raw graphs, at all center-3 edges. Exact
72-digit continuants bound each value. Every nonwinning edge has
upper bound strictly less than a realized lower bound. All candidates
whose bounds meet that lower bound are evaluated by exact positive
periodic quadratic roots; every candidate yields exactly the same
stated rational-linear radical. This additionally identifies the F4
maximum independently as √165/3. Centers 1 and 2 have height <4.
No numerical tolerance controls the theorem.

Run in this directory, Python 3.10+ standard library only:

    for cap in 4.28 4.285 4.289; do
      python3 -B audit.py classify6-$cap.json | diff -u audit-$cap.json -
    done

To replay discovery without overwriting the fixed receipts, copy
`classify6.py` into a separate empty directory and run
`python3 -B classify6.py CAP` for each threshold. The resulting
`classify6-CAP.json` is the corresponding independent audit input.
The discovery certificates and independent exact receipts are saved
here. These do not certify any root/noncentral guard/infinite cover.
