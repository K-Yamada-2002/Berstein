# Synchronizing the two maximal ten-local low-cap backgrounds

2026-12-24 JST. Based on [the verified 10-local classification](../2026-12-24-short-background-10/README.md), merged in PR #114 at main
`9545f601805d7490bb9c8c6107510464bbae2417`. This is a theorem about
background languages, **not a new interval or a spectral gap**.

Let F4 = {1312,1313,2131,3131}, and let A and B be the two
incomparable maximal reflection-symmetric SFTs in the 10-local
classification at threshold 4.268763 (masks 2504896 and 2537472 in
the archived `low-cap.json`). Their maximum Perron heights are both
exactly $(80-\sqrt{10})/18$.

**Result.** There is a reflection-symmetric SFT Y with only 15 minimal
forbidden words of maximum length 11, containing both A and B
strictly, contained in X(F4), and with exact maximum
$(80-\sqrt{10})/18=4.268762352212867814888950\ldots$.
The 15 words are:

    1312 1313 2131 3131 311131113
    1211131113 1311131112 2111311131 2211131113
    3111311121 3111311122
    21113111322 21113111323 22311131112 32311131112

The strict joint witness is the finite word
`111311132212311131112`, which occurs in Y but in neither A nor B.
The old 10-local classification proves that **11 is minimal** for
the maximum forbidden-word length of a reflection-symmetric SFT
between X(F4) and containing both A and B at this threshold. It is
not claimed that Y is maximal among 11-local SFTs. The new grammar
has more permitted tails than either of the two earlier candidates,
although one additional memory digit is necessary.

## Construction and independent proof

Allow a labeled graph to be in mode A or B, changing mode only after
a run of at least K consecutive twos, with optional mode change
resetting the other local grammar to the suffix of those twos.
Retaining either mode forever recovers the corresponding old
bi-infinite language. The primary search trims the graph, computes
extrema by alternating-lexicographic greedy choice over reachable
subsets, and forms the finite-memory envelope via its minimal absent
words. The symmetric envelope retains only absent words whose
reversal is absent. At K=1 the mode-switching graph is unsafe
(maximal height above 4.2740015660783706); at K=2 it is safe.

The independent proof uses **literal suffix contexts**, not the
search's minimized automaton. Trimming vertices with no infinite
past or future preserves exactly the words on bi-infinite paths.
Every one of the 15 envelope bans is absent from each raw graph
(A, B, and the K=2 switch). The strict word above occurs in the
trimmed K=2 graph and in neither A nor B, so it is in the envelope.
Reversal of the forbidden list is unchanged. See
`raw-containment.json`.

For the height bound, start every remaining tail at [0,1] and apply
64 rounds of the inverse digit maps to enclose the minimum and
maximum at each state with **outward integer rounding on the
10^24 grid**, separately for the forward and reverse graph.
Every central marked 3 edge yields independent left and right
tail enclosures, and centers 1 or 2 are bounded by 4. The raw
SFT has 46,390 live states and 45,771 central-3 edges. Every edge
except one has upper bound strictly below the exact radical
lower enclosure. For the remaining edge, raw greedy extremal
sequences are eventually periodic; their prefix/period are

    left:  1112132313 / 2313
    right: 11121323132313 / 2313

The positive fixed point of each integer period matrix is evaluated
in Q(√10), and the sum with the marked 3 gives exactly 40/9−√10/18.
This proves both attainment and sharpness, not just an approximate
numerical cap. The K=2 sofic graph is contained in Y and contains
A and B, so its maximum is also exactly this value. The separate raw
integer cap check confirms K=1 unsafe and K=2 safe in
`independent.jsonl`.

The shorter 7/8/9/10-local symmetric envelopes constructed from
this switch have larger maxima; the full 10-local classification,
rather than those numerical envelope comparisons, is what proves
minimality above.

## Candidate alternate root (not interval inclusion)

The alternative entrance 1132233/1222213 from the independently
verified point inside the fixed 112/123 local hole now also passes
both raw noncentral guard checkers for this enlarged 11-local
language, threshold 4.268763 and radius 24. The Python checker also
checks the two-padding construction. With memory 1, menu
restrictions 12/23, W100 and D192 the physical chart has 72 states
(40 ordinary); the candidate row 380480, atom 124, has inward
physical height band

    [4.2708936870903399455417430781304,
     4.2708937140584259064422928470602]

conditional on adequate closed rows. The guard is verified; the
candidate band is **not an accepted interval**. The exact
closure remains a separate search. On the 199,065,600-atom full
chart, the depth-three finite cylinder tests remove 16,387,987
atoms at one sampled ratio and 18,132,318 with the continuous-ratio
test. All exclusions from each test were independently replayed;
their union removes 18,387,310 distinct atoms. The independent
continuous-ratio witness audit made 5,555,025,151 cylinder-pair
comparisons. Candidate root 380480:124 remains. These are
necessary uniform-chart exclusions, not excluded spectral points.
The fixed-chart test can be regenerated using replay-support.sh
with the same two arguments and the previously merged exact method.

## Reproduce

```sh
bash research/2026-12-24-island-switching/replay.sh "$(pwd)" /fresh/work-directory
```

The literal-state integer audit may take a few minutes. All outputs
are compared against pinned receipts; only the small fixed inputs,
sources, and reports are included. No registry, figures, or upstream
changes.
