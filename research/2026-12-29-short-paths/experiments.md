# Runs for short restrictions

29 December 2026 UTC. Base `b84f719f79774e72f26f619b253a019e9983e837`.
Pinned source `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local Python 3, `-BS`, zsh. CPU times are user + system / per-process
limit in seconds. Outputs below without a saved verifier were used to
propose tests, never as certificates.

## Selecting tests

* Inspect `eight.possible(k)`, `eight.cap` on all paths and paths
  from only 17 and 21 for $k=8,\ldots,1$, .84+.03/7. Print the
  ordinary masks, possible seven-step words and winners for
  $1\le k\le7$, .70+.03/6. The two-source calculation alone does
  not solve the unrestricted minimization. Also counted projected
  state and allowance pairs for eleven and pair from `branches.cost`
  with the pinned chart, .10+.03/4.
* Use a work-directory proposal script on lengths 7 (4.01+.04/11),
  then 6 down to 1 (5.76+.03/16). Input `eight.possible(k)`.
  Repeatedly choose a smallest set of exclusions meeting all known
  necessary rows. If its supremum is too large, remove subsets of
  the allowed indices by recursive bisection while retaining that
  violation. What remains is a proposed new necessary row. Initially
  estimated the two tails using up to 35 digits in double precision
  with tolerance $3\cdot10^{-14}$ above the all-excluded value.
  Comparison pilot using `eight.cap` with and without the old rules,
  limit 10, status not retained. No reliance on that pilot.
* Strong connectivity and fixed-connector inspection .69+.03/6
  and .57+.02/4. Initial exact run 1.92+.03/11 stopped on the
  incomplete five-clause proposal at 7. A diagnostic import stopped
  at .05+.02/6 on the local name `check`. Renamed to `shortest`.
  The direct comparisons (1.04+.02/6) gave a strict discrepancy
  about $3.463\cdot10^{-16}$ on all five proposals. Switching to
  rational enclosures in the new-row search gave the three further
  singleton clauses 37, 51, 53 (2.43+.03/15). All seven lengths
  passed the exact test 2.26+.02/11.
* Test `evaluate(graph(k),False)` for $8\le k\le20$ to guess the
  no-connector formula, 6.70+.04/9. Direct trials of the reset
  costs and `Proof.run` on the reverse side for $k=10,14,\ldots,30$,
  .64+.04/5. The finite and symbolic verification took 1.51+.03/10.
* For the intermediate budgets a first search working down from
  the unrestricted cap reached length 7, budgets 1 and 2, before
  CPU stop 10.95+.06/11. Next use upper proposals from subsets of
  one shortest solution and one-step additions to a previous optimum.
  Add necessary rows against that threshold and enumerate the
  remaining hitting sets of the given size. The proposal code used
  a scaled integer evaluation of 230 digits. Length 7 complete and
  6 through budget 1 before CPU stop 22.94+.07/23. Repeated lengths
  6 to 1 in 33.38+.17/50. Checked all 35 levels independently in
  `frontier.py` (11.69+.05/29).
* With both optimal cores fixed, inspect first differing incoming and
  outgoing edges at every one-step choice (5.40+.06/15). Try all
  one-step extensions still attaining the optimum, lengths 7, 6, 5
  (1.50+.03/15). Quadratic and connectivity pilot .58+.03/8.
  `twobans.py` passed in 6.46+.07/18.

## Final checks

Cleaned imports and added explicit assertions for the fixed letters
and the number of solutions attaining the optimum without the old
rules. The four commands here produced byte-identical results
to the preceding exact runs, in order 2.55+.04, 12.13+.03,
1.53+.02, 6.46+.03, each with limit 24.

```sh
d=research/2026-12-29-short-paths
for f in shortest frontier bulk twobans; do
  (ulimit -t 24; time python3 -BS "$d/$f.py") | cmp - "$d/$f.json" || exit 1
done
shasum -a256 "$d/"*.json
```

|File|SHA-256|
|:--|:--|
|bulk.json|`269ad7999aa5726006c9746103eb2d4ab973590377a3f80dcaeeb1d3de0b25d0`|
|frontier.json|`8769ba1fa686a30d95c1464e8bc2fd6e95473452db50de7dbae8dbd4a4fd41da`|
|shortest.json|`aabd397537a8b3f95f8208996deddb69d914170ba7ace5b479b5c611fcc9940a`|
|twobans.json|`8ea5069283a92e67fb56bc4b8e3517109bae9af5334b245e5efb5f3e3094abe3`|

Next question. Which restrictions outside the active list achieve
a bound below 4.3 while leaving enough transitions for a closed
interval proof? This calculation did not test any table closure.
