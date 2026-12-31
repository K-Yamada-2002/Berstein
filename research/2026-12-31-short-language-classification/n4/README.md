# Exact classification of small ordinary backgrounds

31 December 2026 UTC. Fixed main `92d338f73e217600475597cf36b237d01e5b2ee9`. No interval, no gap, no Lean claim. This package explores independent interior routes at lower heights. Distinguish the exact finite-type language classification and exact pressure signs from a spectral interval claim.

## 1. Exact classification

Let `X` be a reversal-invariant SFT on alphabet 1,2,3, defined by bans of length ≤ n, containing the full two-digit shift on 1,2. Retain its strongly connected component containing the all-2 state (length-(n−1) suffix `22...2`). Only this component is classified; if an SFT has other disconnected components, the result below does not classify or optimize them. For each threshold T we classify the maximal **actual n-block languages** in this component with all ordinary Perron heights ≤T. `classification-summary.json` contains the complete results and bounds. Reversal representatives list *both* a word and its reverse implicitly; a palindrome needs just one ban.

| T | n=3 maximal | n=4 maximal | largest n=4 live n-block count |
|---:|---:|---:|---:|
|4.1|2|3|71|
|4.15|3|10|71|
|4.2|3|4|73|
|4.25|1|2|75|
|4.3|2|1|77|

In particular for T = 4.2, let F = {1312, 1313} with reversals. Every safe component is contained in one of the four SFTs obtained by forbidding F, one of `1113` and `1131` (and its reverse), and one of `1323` and `2313` (and its reverse). Their greatest heights are bounded, respectively for pairs `(1113,1323)`, `(1131,1323)`, `(1113,2313)`, `(1131,2313)`, to about 4.1975812422830305, 4.1975812422830305, 4.180653369483397, 4.1760563174820815. Both allowed histories and strict caps are checked. At T=4.25 exactly the two variants with no second choice (just F plus 1113 or 1131 and reversals) are maximal, both reach about 4.216370213557839. At T=4.3 only F remains. These classifications do not require that the SFT contain one of the formerly investigated F4-intermediate languages.

### Exhaustion argument and independent replay

The original SFT can be represented by its actual length-n block set. Every retained edge in the all-2 SCC is on a bilateral path. Moreover a finite word whose length-n blocks are all retained in this edge set is itself a path in the SCC and so extends bilaterally. This uses that the memory is n−1, and is not valid for arbitrary sofic constraints of a longer memory.

For all pairs of R-digit arms `l,r`, R=4 or 5, evaluate the exact lower bounds of `[0;l,...]` and `[0;r,...]` using an arbitrary remaining tail in [0,1]. If the sum plus 3 strictly exceeds T, every safe SCC must omit at least one length-n block of `reverse(l)3r`. Binary blocks cannot be omitted, and reversal symmetry identifies opposite words into orbits. Thus this finite word gives a necessary hypergraph clause (at least one of its nonbinary reversal orbits must be forbidden). There is no assumption that these unsafe words enumerate every cause of exclusion. Reversal permits retaining one of the two arm orders. Remove duplicate and inclusion-superfluous clauses; any finite subfamily of valid necessary clauses suffices to prove completeness when all resulting maximal candidates are independently safe.

Generate all inclusion-minimal hitting sets of the clauses by branching on the currently uncovered clause, adding each of its bits, and deleting any resulting superset of another candidate. Inductively every satisfying mask contains a retained mask. For every minimal hitting mask extract the all-2 SCC, i.e. the intersection of forward and backward reachability. This SCC contains every all-2-connected sublanguage consistent with that mask. Each SCC is reversal-invariant because reversing every path maps it to a path in the same component; this is also checked. Delete duplicate and strictly contained actual SCC edge sets, leaving the maximal permitted candidate languages. An exact universal upper height bound on **every** such retained SCC proves the necessity clauses sufficient within the scope. Lower witness enclosures plus maximality permit comparing the distinct languages.

For the independent upper check, enumerate all legal `reverse(l)3r` with |l|=|r|=n−1. The past and future arms beyond the fixed center can be extended independently: any outward continuation from the boundary state can be spliced as all restrictions are length ≤n and all states are in the SCC. In each direction greedily maximize the continued fraction: for the next digit at odd position choose the smallest available digit, and at even position the largest. Alphabet comparison alternates and each edge in the SCC has an infinite continuation, so the greedy sequence is maximizing. Read 80 digits and evaluate the continued fraction by a different exact backwards rational interval recurrence from [0,1]. The initial center windows exhaust all possible 3 centers; all 1 and 2 centers are <4 (both tails are <1). Every retained candidate has an upper bound ≤T, strictly. The maximizing arms independently give corresponding rational lower bounds (high precision, but not a symbolic exact radical expression). Candidates without a 3 use the safe upper bound 4, not a claim of sharp maximum.

`verify_constraints.py` checks the necessity clauses by an independent recurrence, recomputes the full hitting family, extracts actual SCCs, and verifies all raw candidate heights (without using the saved maximum). The code does not trust the original exhaustive enumeration of all R-digit pairs: even if some necessary clauses were omitted, checking all resulting candidates would prove completeness. `verify_fast.py` is an additional bitmask center-window variant of the same argument with rigorous directed 2^-80 rounding; outputs only maximal SCCs. Complete raw classification at n=3,4 is in `verify-*.json` and `maximal-*.json`.

## 2. Exact pressure separation at cap 4.2

Use the positive continuant pressure. For `r` the ratio of previous to current continuant, appending digit d maps r to `1/(d+r)` and changes q^{-2s} by `(d+r)^(-2s)`. Partition [0,1] into M closed bins. The exact map of each bin has endpoints rational and intersects a finite list of successor bins. At each state/bin the transfer of any positive integer vector is bounded below and above with rigorous integer enclosures of the weight and min/max successor entries. `pressure-vector.py` uses iteration only to propose vectors (normalization is not evidence), then checks pointwise lower transfer/vector ratio >1 or upper ratio <1. Integer `root` comparisons certify each power bound (rational 2s), with scale 10^12, no floating evaluation. The checked signs imply exponential growth/decay of continuant partition sums by iteration and positivity. Finite strongly connected CF graph-directed systems have separated cylinders and uniformly bounded distortion (q^{-2} comparable to cylinder width for tails in [0,1]), hence the usual pressure bounds imply Hausdorff-dimension bounds for their one-arm limit sets.

At mesh 512, the fourth maximal language at T=4.2 (mask `33557508`, choose `1131` and `2313`) passes the lower test at s=.662 and upper test at s=.664. **Its one-arm dimension is strictly between .662 and .664**, while each of the other three passes the upper test at s=.660. Thus the maximum dimension in this restricted class is realized by this maximal language; it is the only maximal candidate achieving the largest dimension, and all languages not contained in it are strictly worse. This is not a theorem that every proper subshift inside it has strictly lower dimension. It is a selection criterion for a future covering attempt, not a sufficient test for stable intervals. In particular the dimension is larger than 1/2 without a closed recursive cover.

The table `pressure-grid-4-4-4.2.json` records the exact local margin signs. Smaller mesh 128 brackets are also saved. At T=4.15 the higher-dimensional families `33557540` and `34081796` are above .640, with the other candidates ruled out above .660, but no precise ordering between those two is asserted.

## 3. Reproduction

Python 3 standard library. From this directory:

```sh
for T in 4.1 4.15 4.2 4.25 4.3; do
  R=5; [ "$T" != 4.2 ] || R=4
  for n in 3 4; do
    python3 finite_constraints.py "$n" "$R" "$T"
    python3 verify_constraints.py "constraints-$n-$R-$T.json"
    python3 select_maximal.py "verify-$n-$R-$T.json"
  done
done
python3 classification-summary.py | diff -u classification-summary.json -
python3 pressure-grid.py maximal-4-4-4.2.json 512 80 .660 .661 .662 .663 .664
python3 pressure-grid.py maximal-4-5-4.15.json 128 64 .64 .65 .66
```

The pressure-vector outputs include integer ratios; no emitted timings are required to match. Cover discovery experiments are separate and are not used in this classification/pressure theorem.
