# A strict common safe background by synchronized switching (2026-12-24)

This is a structural result, **not a new interval in either spectrum**.
We enlarge two previously considered short-forbidden-word languages A and B
without increasing their common safe height cap. Their exact forbidden words
are in `source/config.json` (the earlier discrete A/B experiment).

## Construction and result

Keep a current mode A or B and its local legal-word automaton. While reading
legal digits, permit an optional change of mode only after at least K
consecutive twos, resetting the new mode to its state after those K twos.
Discard vertices without an infinite past or future. Every finite word of
A or B occurs in the resulting labeled graph: a path can simply stay in its
original mode. The product-of-subsets BFS in `finite_type.py` independently
checks inclusion at *all* lengths and produces a strict witness
`1213112212131` (allowed in the switch graph, neither A nor B).

K=1 is unsafe: its maximum exceeds 4.3260192894, above the current connected
interval's lower endpoint 4.311899782449943131. K=2 is sufficient: the
55-state, 148-edge recurrent graph has the exact cap

    B = (38327 - 1241*sqrt(10))/7982 = 4.310024232489481...

Here cap means the supremum of all Perron heights at every edge in every
bi-infinite legal digit path. For each central labeled edge, choose the
alternating lexicographic extremal past and future, maintaining **all**
states able to follow the chosen digits. Because a continued fraction is
strictly monotone with alternating digit parity, this gives the true maximum
height at that edge. Exact finite-CF outer intervals with 100 digits prove
146 edges have upper bound strictly below B. The two remaining edges have
exactly the ultimately periodic extremal arms

    121133(1323)^infinity, 112313(2313)^infinity

(up to left/right interchange), with central digit 3. The exact quadratic
continued-fraction calculation verifies that their sum plus 3 equals B.

## A simpler finite-type envelope

Enumerate minimal absent words up to length n by following reachable state
subsets; enforce reversal symmetry by retaining only words whose reverse
is also absent. For n=7,8,9 the symmetric envelope has 5,9,13 forbidden
words and caps approximately 4.3260192894, 4.315759 and 4.310024232489481.
The nine-local (max forbidden-word length 9) envelope is safe. Its exact
forbidden-word set is stored in `receipts/safe-envelope-9-sym.json`:

    1313 3131 21312 111312 213111
    21131212 21131213 21213112 31213112
    111213112 211213112 211312111 211312112

It is a **strict superset** of the switch language, as shown by the separating
word `121311212131`, and therefore of both original languages. Its suffix
automaton has 40 recurrent states and 92 central edges; 90 strict bounds and
two exact periodic ties establish the same radical B. This does not assert
that the switch language itself is of finite type or that the envelope is
maximal among safe backgrounds.

Independent audit `independent_switch.py` retains literal recent digits,
not the original prefix automaton, and bounds rational continued-fraction
extrema by interval dynamic programming, not alternating greedy choices.
At depth 50, its K=2 graph (1434 vertices, 4668 edges) and nine-local SFT
(5803 vertices, 16954 edges) give identical tight rational bounds enclosing B;
K=1 (1590 vertices,6201 edges) fails the safe cap. `raw_containment.py`
independently verifies the thirteen forbidden words cannot occur in
A, B, the switch graph or the SFT; proves reversal closure; reproduces
both strict separating words; and checks a long finite central periodic
witness in B, K2 and the SFT. For the SFT, repeating more periods adds no
new length-nine windows, so this also verifies periodic witness legality.

## Candidate chart and entrance guards

The nine-local envelope admits a single 46-group-state chart (instead of
80 in the older disjoint A/B chart), with W=80,D=192,T=64, scale=2.42,
memory=1, group `23+12`. `candidates.py` enumerates short legal prefix pairs,
computes exact rational physical band binding and checks each candidate
against the fixed Python and independent directed Node finite guards at
radius 24 and threshold 4.3101. Three best accepted candidates are:

| pair | row:atom | inward physical band |
| --- | --- | --- |
| 112 / 1212 | 81388:120 | [4.311828923739909208905127, 4.311918920234987812002274] |
| 112 / 12111 | 81141:44 | [4.311858933788078652035365, 4.311945609739630347611930] |
| 1121 / 1212 | 88699:144 | [4.311874138667442259610036, 4.311918825931873605933663] |

These are genuine chart entry/height bands with independently checked
noncentral guard, but **not accepted closed-cover roots**. Their entire
normalized height atoms still need an infinite successor-closure proof.
No certified interval ledger or figure should change on their account.

## Reproduction

From a checkout retaining `research/2026-12-19-kf-obstructions/language.py`,
`research/2026-12-20-width/{chart,verify}.py` and the two finite guard programs
in `research/2026-12-04-finite-guard`, use:

    bash replay.sh /path/to/Berstein /path/to/output

The exact baseline used was commit `3c82124eead8affc6c7fa13caae1c7f4ddbef746`.
The script copies source into its output directory, so the tracked files
are not changed. Requires Python 3 and Node. The independent raw rational
DP is the longest part. All numerical cap comparisons and binding
computations are rational; approximate decimals are solely presentations
and prefilters for choosing candidate roots, never proof inequalities.
