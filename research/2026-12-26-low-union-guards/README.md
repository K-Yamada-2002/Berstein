# Safe backgrounds and local outer obstructions near 4.30–4.3113

26 December 2026, base Berstein main `248cac3abf3c38da8c025a7d2d8cf5f4bccd92ae`; fixed upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
**No new spectral interval, global gap, or exact left endpoint is claimed.** This package contains independently replayable background-language theorems, candidate root/guard bindings, and exact local geometry comparisons. The search checkpoints and unclosed donor masks are separate exploratory records.

## 1. Shorter equivalent descriptions and strict safe-language unions

Let $X(B)$ be the bi-infinite ternary shift defined by a reversal-symmetric finite forbidden list $B$. For $a\in X(B)$, write

$$
\lambda_i(a)=a_i+[0;a_{i-1},a_{i-2},\ldots]+[0;a_{i+1},a_{i+2},\ldots].
$$
The maximum central height is also the uniform maximum over all positions.

Direct finite-window safety at radius four first yielded 19 and 29 bans, respectively. The actual languages have the following **equivalent shorter forbidden lists**:

| language | minimal absent words | maximum ban length (minimal possible for this language) | sharp maximum |
| --- | ---: | ---: | --- |
| compact 4.30 | 11 | 9 | $(290-21\sqrt{10})/52\approx4.299849406470462$ |
| compact 4.3075 | 13 | 8 | $(975897-13345\sqrt{165})/186781\approx4.307062127506084$ |

The complete lists are in `compact-safe-4.3-r4.json` and `compact-safe-4.3075-r4.json`. The lower family strictly contains the prior CP18 at unchanged sharp maximum, and is properly contained in CP20. The higher family is incomparable with CP12 and CP15. Periodic witnesses and actual-language inclusion tests are in `literal-audit-v2.jsonl`.

A further construction forms an $L$-local envelope of the **union of two actual languages**, not the union of their forbidden lists. Its permitted length-$L$ words are exactly those occurring on bi-infinite paths in at least one source. Every shorter minimal absent word is removed only if an earlier absent factor already forbids it. The resulting two useful families are:

| source union | listed bans | max length | sharp maximum |
| --- | ---: | ---: | --- |
| direct radius-five 4.30 language and CP20 | 19 | 9 | $(10260340306372-30887100\sqrt{10})/2385941339427\approx4.300291236518728$ |
| direct radius-four 4.3075 language and CP12 | 25 | 9 | $(21537-28\sqrt{10}-293\sqrt{165})/4102\approx4.311263549479864$ |

Both envelopes **strictly contain each source language**, with cyclic witnesses in `envelope-independent.jsonl`. Neither is asserted maximal among safe languages. Reversal symmetry, all-two synchronization, and exact caps are checked, not inferred from the union property.

### Independent proofs

All ternary fractional tails lie in the invariant interval $[1/4,4/5]$. For a centered legal nine-digit window, compute both four-digit continuants with this free-tail interval. Enumeration of **all** legal windows yields uniform rational caps (66821/15540) and (12082/2805); centers 1 or 2 have height at most (18/5).

Use literal suffix states of length one less than the maximum ban length, and prune vertices without a predecessor or successor in the remaining graph. This gives exactly the words on bi-infinite paths. Testing the occurrence of each forbidden word of one language on this raw graph checks actual inclusion. If a forbidden word occurs, a path from the all-two loop to its origin, the occurrence, and a return path to the loop give a cyclic legal counterexample. The replay verifies every finite cyclic window directly. The shorter-envelope test also enumerates all actual words at length $L-1$ and compares them to the envelope's legal words: the compact 4.30 language has a strict 8-local envelope, and compact 4.3075 a strict 7-local envelope. Any SFT with an equivalent description using bans of length at most $L-1$ would equal that envelope, contradiction. This proves minimality of the maximum ban length, a different statement from the minimal absent-word list.

For sharp maxima, a separate raw literal graph calculation takes outward dyadic past/future interval hulls via reciprocal maps; every centered digit-3 edge bounds a possible height. For all potential maximizing edges, reversal and alternating-lexicographic greedy continuation give actual eventually periodic left/right tails. The positive fixed point of each period's integer Möbius matrix is evaluated exactly in its quadratic field. Compare all remaining edge upper bounds to a rational lower bracket of the sharp radical. See `sharp.audit.jsonl` for extremal tails, strict edge counts and exact values; no numerical tolerance enters the result. The upper-cap and language proofs use neither the width chart nor the exploration checkpoint.

## 2. Conditional physical roots and local sumset holes

The width charts are built by the existing rational chart generator. The independent audit reconstructs a literal future graph from the bans (not the chart's DFA quotient), checks every reached chart-state/future-state pair, exact extremal tails, ordinary and restriction hulls, shape invariance, actual prefix denominators, width-ratio bin, orientation and exact inward root atom. For the radius-four safe backgrounds it checks 173 and 180 candidate physical root atoms. All have strict noncentral margin. Some have extra fixed 3s; these are bounded directly by exact continuants of the fixed prefix and independently extremized legal tails. All remaining 3s have a full safe four-digit window entirely within an arm.

Examples of guarded **candidate** bands, conditional on a genuinely closed recursive table:

- `11211 / 12111`, 4.30 radius-four chart row 22552, atom 63:
  [4.3047999908118582377887455930107, 4.3048352433624783707031521823581].
- `11331 / 12132`, same chart row 177116, atom 63:
  [4.3012016082895825819881606222242, 4.3012061388928198719849254802871]; all fixed other 3s below 4.178.
- `1122 / 12111`, 4.3075 radius-four chart row 365118, atom 63:
  [4.3103165733890609747048347919350, 4.3103543250596337103305553940073].

The 19-ban union chart uses a simpler graph-cap guard rather than a full finite-window proof: each fixed root consists entirely of 1 and 2. A literal-state product verifies that every allowed continuation of such a root also follows an infinite all-two past. For a 3 beyond this root of length (n), compare to this bilateral background. The outward tail is identical and the inward tail agrees through at least the reversal of the fixed root. The width of a prefix cylinder with denominator $q_n$ is at most $q_n^{-2}$ (continuants are invariant under reversal, and appending further positive digits cannot decrease the denominator). Thus the noncentral height is at most the global background maximum plus $q_n^{-2}$. The graph-cap check verifies strict margin for all 100 union candidate roots.

One matched physical root, used for search in both languages, is `1121122 / 12112111`. Canonical left state 33 (old chart state 9), odd, has past shape (31/74); right state 1, even, shape (43/68). The same physical band is [4.3016747683912783095089411550231, 4.3016757592789809281588683432142], union row 919358 atom 64 (old row 170558 atom 64). Its union guard is <4.300508.

The Markov implication requires actual continued-fraction realization of each point in one of these candidate bands; noncentral guards alone do not supply that. For the Lagrange implication each legal finite continuation can be extended to the all-two loop; the independent literal graph checks this for every state with infinite future. Truncate an actual realizing pair farther and farther from the center, connect both ends legally to all-two tails, and place increasing truncated blocks separated by successively longer two-only padding. All other positions in one isolated padded block are capped by the strict noncentral guard (or by the same guard with a vanishing continued-fraction tail error). The differences caused by inserting distant blocks tend to zero: sufficiently late positions agree on arbitrarily large neighborhoods with a padded block or an all-two background. The marked heights converge to the given (x), and the limsup is (x). This argument is conditional on the missing recursive realization, not a proof of interval inclusion.

### Exact negative local results

For a physical root and depth (k), enumerate all legal (k)-digit continuations of the two fixed prefixes. Each finite cylinder has an exact rational hull by putting the residual tail in $[1/4,4/5]$. An outward dyadic sweep of the sums, intersected with the candidate atom, found positive open holes in 13 of the 173 low-background atoms and 14 of the 180 higher-background atoms at depth 8. The independent Fraction checker verifies a closed middle portion of each hole against every possible right cylinder via ordered interval search. These exclude coverage by that fixed physical prefix pair, **not** membership in unrestricted $L$ or (M). All 100 union candidate roots had no hole detected at this depth; that is not a positive proof.

A finite outer multiplicity statistic counts the number of finite-cylinder-pair outer hulls containing each point of a physical candidate atom. Event sweeps report the minimum/quantiles on positive-length pieces; the statistic is a heuristic for choosing robust roots, not a count of actual infinite representations. The files `stats6.jsonl` and `stats8.jsonl` (union `outer8.jsonl`) retain the samples.

## 3. Why an initial frontier failed: necessary row holes, not merely search depth

A 4,096-pop raw rooted attempt on compact 4.30, row 22552 atom 63, removed exactly 3,882 normalized grid atoms. A separate raw exact outer calculation uses finite depth-three tails, rational shape samples (midpoints/endpoints) and ratio cut endpoints. For each removed atom it finds a positive interval missing from all finite outer pair hulls at one of these sample parameters. The formula for normalized cylinder coordinate is
$$
P_r(x)=\frac{x-m}{M-m}\frac{1+rM}{1+rx}.
$$
It is increasing in (x), decreasing in both (m,M) across the true hull. Thus use inward extremizer directions and outward rational/dyadic rounding to enclose each finite child hull; the pair sum under $\lambda$ has hull $(X+\lambda Y)/(1+\lambda)$, with appropriate orientation. A hole at **one** parameter in the claimed uniform chart rectangle suffices to disprove that entire row atom (not to disprove the physical root). The independent Fraction checker verifies all 3,882 witnesses at depth 3 (68,490 left-cylinder checks) and again at depth 4 (201,585).

The same root with independently audited reachable S16 shape support (75,188 length-seven paths, 1,917 shorter rooted paths, 677 of 944 cells marked) produced byte-identical exploratory deletions. The old witness shape points need not be supported, so the separate support-aware diagnosis chooses three exact points in marked cells of each state and repeats the outer test. **All 3,882 atoms still have necessary holes in supported shape cells** at depth 3 and 4. The independent integer-continuant support audit checks both the exact mask and the 7,764 witness parameter pairs. Support is sufficient for every physically reachable shape, not a claim that all marked samples are realized; the conclusions concern uniform proof rows.

This distinguishes the failures of the particular chart from true gaps in either spectrum and gives a reason not to simply deepen the same proof search.

## 4. Source-specific two-digit restriction states

The original chart merges several {2,3} restriction states with equal future languages but broad past-shape hulls. The two most implicated partial states, 36 and 37, receive eight and four distinct ordinary sources, respectively. Replace each by one clone per source, retaining the original exact extremal tail hulls and digit successors, but assigning its actual source shape interval. All old ordinary moves and restrictions project exactly; each clone receives precisely the appropriate source-specific zero move and has the same future digits as the old restriction. The independent audit checks all new digit and zero-menu edges, shape inclusion and projection. Chart states increase 59 to 69.

Project the entire original set of 3,882 exact deleted row atoms to every corresponding clone pair (preserving orientation, width bin and height atom). This gives 61,939 comparisons. The finite depth-three necessary-hole test and an independent Fraction replay exclude 61,190 of them (1,098,095 left-cylinder checks). The remaining **749/749** pass an actual exact local inner-cover query against the broad candidate table, and **all 749 also pass the independent original fixed-table verifier** `research/2026-12-20-width/verify.cpp`. This recovers a locally accepted incarnation of 58 of the old atoms in at least one source clone, despite the former exact uniform hole. It does not establish that the donor rows themselves form a closed table, nor that source cloning improves the entire search. An alternate 12-only restriction chart and actual cold-search comparisons are kept in the unclosed record.

## 5. Near-frontier union roots and a sharper graph guard

The separate [high-root supplement](high-guard.md) binds 48 candidate atoms in the 25-ban union below the proved left reach, with exact guards and six local physical-root holes. The [sharper defect guard](sharp-guard.md) compares the actual residual beginning with digit 3 to a genuine all-two background rather than allowing all residual values. Exact Möbius image differences and the parity of the root yield a uniform smaller guard (an additional 16/25 contraction for even root length). Its independent replay verifies 100 more candidate atoms in each of the two union charts and 17 high-union local prefix-pair holes; the low-union finite screen detected none. In particular a shorter high pair 12121 / 112111 gives a guarded physical candidate atom near 4.31171. These are not new intervals.

A separate frozen pending set from the exploratory matched 19-ban union run contains 83,479 distinct missing atoms. Necessary finite outer-hole tests at sampled chart parameters exclude 3,805 of them at depth three and another disjoint 1,775 at depth four. The frozen list membership, all 5,580 distinct witnesses, and every witness's exact rational pair exclusion are independently checked. This is a diagnosis of some current uniform donor obligations, not an exclusion from the physical spectrum, and a survivor is not certified coverable.

## 6. Replay

All mathematical checks require Python 3.10+ standard library and C++17 for the independent local inner-cover replay; the standard-library decoder restores the base64/xz witness fragments and checks their SHA-256 hashes. No network or upstream modification. Run:

```sh
bash replay.sh /path/to/pinned/Berstein /fresh/work-dir
```

Candidate discovery sources are included separately. The proof replay reconstructs the raw languages, exact sharp maxima, guarded roots and local gaps, shape support, source clones, all frozen outer-hole witnesses, and exact original-verifier positive local queries. No assumption depends on the floating root ranking or on a failed sufficient-search result. The output deliberately omits all huge unclosed masks, so replay is not a recomputation of discovery runs or a proof of new intervals.
