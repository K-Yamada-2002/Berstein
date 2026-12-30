# Audit of signed nearest-integer backgrounds (30 December 2026)

Pinned owner commit `4459793365041fdef5b0c92999afefae889a1bac`, source directory `research/2026-12-30-nearest`. No changes to upstream or interval registry. This review concerns finite forbidden languages and a conditional interval transfer, not a proof of a new interval.

## Signed recoding

For every signed letter `(d,e)`, the forward map is `f(x)=1/(d+ex)` and the backward map is `g(x)=e/(d+x)`. The exact invariance checks on J=[.224,.45], P=[−.382,.619] and the contraction derivatives ensure unique bilateral tails. In particular all signs and denominators are safe. The digit identity `a_i=d_i−delta_(i−1)−delta_i` with an inserted 1 for each outgoing minus gives actual regular CF tails by the identities in coding.md: at retained digit right = delta_i + e_i z_(i+1), left = delta_(i−1)+r_i. Their cancelled signed corrections give h_i. Inserted 1s have height <3. For ceilings ≤4.1, a retained 4 is impossible (already at least 4+2/5). Conversely ternary words at ceiling 4.116 avoid 131 because 3+2/(1+.792)>4.116. Greedy pairing of a following 1 with a retained digit, using arbitrarily far-left starts and compactness, permits the signed coding even for arbitrarily long runs of 1s. A reconstructed d=5 would require a retained 3 with two adjacent inserted 1s, precisely the excluded 131; outgoing minus implies d≥3. Thus no forbidden word of ordinary length n is implicitly assumed to correspond to signed length n.

The signed first-level maps have pairwise disjoint ranges on J, which validates bounded-distortion pressure sums and cylinder covers. A regular one-sided cut corresponds to one of z, z/(1−z), or 1−z at a following signed position; these are uniformly bi-Lipschitz on J. Finite unions give the same Hausdorff dimension in both encodings; no assumption of injectivity of the entire variable-length code is required.

## Optimality proof

For n≤7 any SFT described by exclusions of signed words of length at most n is determined by its occurring n-blocks. If every n-factor of a longer conflict occurs then the entire longer word extends bilaterally: glue actual left context of the first n-block and right context of the last at the ends; all n-windows and hence all shorter windows are allowed. Therefore the conflict disjunction is necessary. Its completeness as a characterization of safe shifts is not required.

The independent exact matrix-product check of all 503 generated conflicts finds all strict lower exceeds (minimum excess 1243/222009049470). Clause counts independently recomputed by set inclusion, not checker ordering. Every proposed winner hits each conflict. This alone does not show winner safety; that is checked by its whole graph's exact maximum.

Each recursion branch retains a set of absent words cut and a set of occurring words keep. Initially all branches partition according to first occurring winner exclusion; if none occurs, inclusion in winner follows. Splitting an active clause by the first missing factor exhausts all possibilities. If deductions make a required occurring word impossible or an active clause empty, the node cannot contain a valid candidate. The upper language cuts all mandatory conflicts through n+1 in addition to cut words; this is an admissible superset of all candidates. Earlier strict dimension prunes remain valid under added exclusions by monotonicity. Inclusion in the winner is safe; proper inclusion of a closed invariant subset of an irreducible winner omits a word, and gives a strict dimensional drop by the uniform bounded-distortion path replacement argument (previous support.md, §1). The loop gcd handles periodic irreducible graphs, and bounded path multiplicity follows from determinism. Thus ties of lists describing the identical shift are not counted as ties of shifts.

For pressure, iteration only proposes a polynomial. The transfer operator orientation (incoming for signed, outgoing for ordinary) respectively sums over predecessor/successor paths; the signed incoming iteration composes f_left outside f_right in the actual CF order. A positive vector with strict uniform residual inequality gives exponential decay/growth of path sums by positivity and compactness, and therefore upper/lower dimension. Exact log-series enclosures bound base powers; the signed coefficient recursion is the binomial expansion of (b+e t)^−p and further columns multiply by (1/(b+e t)−1/3). On |t|=1, modulus of the first factor ≤1 as b≥7/3 and p∈(0,2), second ≤13/12. Cauchy plus the geometric tail at R=.12 justifies the recorded error formula, including outward coefficient rounding. Normalized integer path rescales each column by R^(j−k), with additional rounding charges. A failed test is not an upper bound. No finite floating graph pressure or fitted root is used as a rigorous claim.

## Ordinary non-SFT and safe truncations

The two finite-state subsets reached after a and after a without its first digit are each invariant under appending 11. Then a(11)^j b is absent, its proper prefix and suffix occur, for every j. This proves unbounded minimal forbidden word lengths rather than just nonminimal missing words. At n=7, for example, all `21111 (11)^j 1211123121` are minimal. Ordinary outer shifts allow exactly the occurring k-windows; ceiling is monotone in k. Proving failure at k−1 plus success at k establishes the least safe k, not optimality over arbitrary ordinary languages. Height bounds check the actual regular Perron projection, not merely a signed central digit estimate.

## Transfer

The previous rational entries, both sign rectangles, paired return matrices and noncentral estimates from the established conditional transfer are not re-proved by this nearest audit. The added argument uses positive digit-2 and digit-3 loops, connecting any initial cylinder to a long terminal word that adjusts each past toward the target shape. The identity for P_r after a prefix matrix is exact, and shape update r ↦ e/(d+r) keeps denominators positive. Fixed loop count parities choose the desired sign, then independent even loop powers adjust the absolute ratio by powers of units in Q(sqrt(2)) and Q(sqrt(13)); these have irrational log ratio since a positive power equality would be rational and conjugation contracts. Spectral projections have nonzero coefficients, since (r,1) with r>−1 has positive pairing with the positive loop eigenvector. Any open parameter neighborhood can thus be targeted after arbitrary initial cylinders. Signed H transfers to ordinary all-2 suffix states because a positive previous sign gives the same ordinary fraction. Both directions may read the same nonsymmetric regular language outward; reversing left arms preserves Perron heights. The ≤4.099994 ceiling and the 64-twos guard provide a margin >5e−6 against every q≥4.1 noncentral position, using the previously proved q−.001 rational prefix bound and matching length 32 error <10^−9. Infinite Lagrange gluing follows the earlier transfer via bounded returns to the all-2 state.

The conclusion is conditional on H still unproved for all fourteen candidates; no density-to-interior inference or assertion that 6,184 rational neighborhoods connect.

## Short-language utility

Ordinary outer n=1 consists of only 31 and 213 exclusions, yet one-sided dimension lies within 1e−13 of .6005552741588 and ceiling is 4.070466269319269795 (floor). The asymmetry is legitimate for outward-tail constructions. n=2 six exclusions give .6342329501734 ±1e−13 and ceiling 4.098980425477434281. n=3 reaches .6461383551784 ±1e−13 at 4.099367227987487911, the same numerical ceiling as cp35. These smaller models are natural cheaper Hall/width-cover candidates to compare with the 70-state signed model, but neither dimension nor cap alone establishes an interval. The explicit distinction between finite signed language and ordinary infinite minimal exclusions matters if one tries to shorten the bans or reuses an ordinary checker.

## Independent computations and direct thickness diagnostic

The four original commands at the pinned source all reproduced byte-for-byte, including the full unbounded-integer and normalized C++17 GNU UBSAN branch traversals. CPU/wall times in replay.log: 39.3/40.3 seconds (winner brackets), 40.1/47.2 seconds (outer brackets), 291.9/358.0 seconds (full optimality), 51.5/65.9 seconds (normalized optimality). The 6,425 nodes and 1,098 strict pressure bounds are complete. The JSON digests were:

- winners.json: 99acbe091b85465ab382b9ed171819f5f7d7dee57dace6426f5510a50259f6d4
- outer.json: 9f0f0fd1a283c1fc839c3064970059d2efd81a5291ae41ef803dfeb998a3bf5a
- proof.json: 5c7315deb1eb92bd1a37feb69b5b62eaca3ed61704877f6bc42a6c5130d942b2
- accelerated.json: c8a15b12acfe4c36bbe12f3f350e4121f89b9a40a421e1ee6b0412d9a7247ef9

The independent code builds explicit length-(n−1) block graphs rather than suffix-prefix automata; trims with incoming/outgoing degree queues, refines using inverse-letter partitions, and constructs its own ordinary conversion NFA from signed preceding-sign states. It independently enumerates all occurring prefixes up to length k, tests missing extensions' suffixes from all states, and thus obtains precisely the owner's minimal bans. Both minima and maxima of both tails are confined on a directed integer grid 10^−36 using 78 iterations. This rechecks every one of the seven signed and regular ceiling floors and seven outer floors, with the ordinary k−1 ceiling strictly >4.1 (see independent.jsonl). It checks the pumping witnesses and strongly connected markers. Independent wall time 182.2 seconds, CPU time 130.2 seconds. The full ordinary outer graphs are saved solely for reproducibility of the diagnostic below.

**New finite obstruction to a direct Newhouse test on the intact regular outer tails.** Let K_i be the full ordinary forward tail set at a graph vertex, P_r(x)=x/(1+rx), 0≤r≤1. Any bounded complementary gap (a,b) whose two endpoints lie in K_i gives an upper bound on the usual Newhouse thickness:

  tau(P_r(K_i)) ≤ min( (P_r(a)−P_r(min K_i))/(P_r(b)−P_r(a)),
                       (P_r(max K_i)−P_r(b))/(P_r(b)−P_r(a)) ).

This holds because each bridge from a gap endpoint must end at or before the corresponding extreme of the whole set. Choose a genuine first-level gap between consecutive child hulls; they are separated by the disjoint digit intervals. The two ratios simplify to
`(a−lo)/(b−a)*(1+rb)/(1+rlo)` and `(hi−b)/(b−a)*(1+ra)/(1+rhi)`. The left increases with r and the right decreases; bound each separately at the corresponding extreme of [0,1] and take their minimum. Directed rational endpoint enclosures make this an upper bound. If the state has only one outgoing digit, follow it until a branching state: P_r composed with a whole prefix is an affine transform of P_r' with r'∈[0,1], so the same upper bound applies. Strong connectivity and branching guarantee termination. Thickness is invariant under nonzero affine transformations including reflection.

For each of the seven regular outer graphs every state has a strict upper bound below 1, uniformly over [0,1]. Ceilings rounded upward at 10^−6: 0.634983, 0.700529, 0.790663, 0.805911, 0.805911, 0.805911, 0.805911 (all 253 states). Exact per-graph fractions in thickness.jsonl. Thus the usual direct sufficient test tau(K)tau(K')>1 cannot apply to any pair of these intact regular tails, even after arbitrary admissible pasts, rescalings/reflections, or choosing a cylinder on either side. This does not imply that their sums have empty interior, that (H) fails, or that a selective sub-Cantor or adaptive Hall construction is impossible. The diagnostic rules out that particular sufficient test, not the problem itself.

### Reproduction

From repository root (Python 3.12, assertions active; `g++` with UBSAN):

```sh
d=research/2026-12-30-nearest
a="$d/audit"
python3 -BS "$a/conflicts.py" | cmp - "$a/conflicts.log"
python3 -BS "$a/independent.py" | cmp - "$a/independent.jsonl"
python3 -BS "$a/thickness.py" | cmp - "$a/thickness.jsonl"
```

The independent script recreates the seven outer graph JSON files; it does not read the owner's graph construction. The pinned conflict list is independently validated by matrix products. To regenerate the conflict list from owner source:

```sh
PYTHONPATH="$d" python3 -BS -c 'from nearest import forced; import json; print(json.dumps(sorted(forced(13)),indent=2))' | cmp - "$a/conflicts.json"
```

The owner source imports its original models.py; its dependencies chart.py, polynomial.py and the five pinned fiber input files were matched against the current main's blobs. The source models.py is included as a prerequisite only, not an assertion of the other order-nine results.

### Thickness of the signed winners and their true ordinary images

The same test applies to signed first-level cylinders (order them by actual directed hull endpoints), with r∈[−.382,1] and adjusted right bridge ratio at the negative left endpoint. In ordinary image coordinates all 260 states still satisfy a strict upper bound below 1. Their rounded uniform bounds at n=1 through 7 are .209006, .700529, .790663, .805911, .805911, .805911, .805911. Thus the direct test is also ruled out for the full tails of the particular determinized ordinary images, not only their finite-type outer languages.

In signed coordinates the first-level bound is below 1 for all states only at n=1 (.209006); n=2–7 have respectively 1,2,2,2,2,5 states whose computed upper bound is ≥1. Tightening to the directed hull of attainable past shapes at each vertex (70 backward iterations) gives upper bounds .205144, 1.067171, 1.486700, 1.515656, 1.515620, 1.515510, 1.515510, with the same counts below 1. This does **not** give a lower bound on signed thickness, so it does not establish any successful thickness criterion. The exact rational receipts are in thickness_all.jsonl and thickness_attained.jsonl; the two additional passes took 4.7s and 12.9s wall. These reports concern the specified state tails and P_r, not arbitrary alternate signed/ordinary presentations or arbitrary subsets.

```sh
python3 -BS "$a/thickness_all.py" | cmp - "$a/thickness_all.jsonl"
python3 -BS "$a/thickness_attained.py" | cmp - "$a/thickness_attained.jsonl"
```

### Optional alternate branch traversal partial check

After the complete original and GNU UBSAN replays and the independent finite graph checks, a third diagnostic replaced the suffix graph constructor by an independently implemented trie/failure automaton with inverse-partition minimization. It reused the owner's exhaustive traversal ordering and normalized pressure verifier. It completed n=1–6 with every parsed receipt identical to accelerated.json. The alternate n=7 run was deliberately interrupted to free the computer for a distinct numerical certificate audit. Its unfinished branch is neither a certificate nor a failed theorem; the original two complete n=7 replays are unaffected. The six receipts are preserved in alternate-partial-n1-n6.jsonl. No claim of a complete third traversal is made.
