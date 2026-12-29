# Arithmetic and diagnostic record

29 December 2026 UTC. Source Berstein
`1a8c5e48a29e45fc8b365eef2f1d8dfb937782d1`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Python 3.12 standard library. CPU seconds below are local user
+ system / per-process limit. These small arithmetic checks ran
while a separate ordinary cover was in progress. The proofs here
do not depend on the result of that scan.

## Discovery

Scratch directory `work/alternation`. Files there are disposable.
For the four gaps take the windows and endpoint words of
[the earlier classification](../2026-12-28-largest/order.py).
The scratch prefix trials apply the `scope.py` scan with the
changes below. Each trial uses the indicated gap ranks 1–4,
equal outward depths, reflection to prune at identical prefixes
and a stop on more than 20 remaining pairs.

* `raw`. Ceiling at the upper limit separately for each gap.
  Use the earlier 15 bans per rank, first depth cap 10.
  Missing import .07+.04/5, dead vertex on rank 3 .09+.01/5,
  corrected .13+.01/5. Keeping only live vertices gives
  termination at depths 6,8,8,8.
* `raw2`. Same with ceiling 4.5217317 throughout, .13+.01/5.
  `raw3`. Union of the bans, omit the initial inward test,
  .54+.01/6. More than 20 candidates still present at
  depths 7,8,8,8. This trial does not isolate the gaps.
  List of ban lower bounds .03+.01/4.
* `raw5` and `raw6`. Use 4.5221, keep the 16 bans passing
  that threshold and reinstate the inward test for the
  independent model. Depth caps 10 and 22. .19+.02/4,
  .30+.01/6. Rank 3 survives, growing to 54 pairs at depth 16.
  Compare the first 48 letters of the two extremal digit pairs
  at the upper endpoint of rank 3. In the outward arm with
  prefix `12132131`, only changing the 14th digit to 2 and
  15th to 4 survived the indicated initial check after
  length 8 (.06+.03/5).
* Apply both greedy completions to those two deviations and
  check 38 sites with 80-digit tails, .06+.01/6. Try later first
  differences at indices 14–38 after the 14th digit 2 and the
  greedy maximum, then at 16–23 plus two test periods.
  .47+.01/5 and .31+.02/5. Comparing the approaching heights
  at distances 9 and 18 suggested the common period. First
  period test missing `matrix` .03+.01/4, repeat .07+.02/4.
  Expand the condition for these two sites to tie, converting
  back to 38–50 digits. .03+.01/4. The ideal continuation
  contains `14`. Test the alternatives through distance 65 on
  one arm and 40 on the other, .26+.02/5. The later site 36
  blocks the first tested continuation.
* Compare prefix `12132131312133` and the ban on a following 4,
  .04+.01/4 and .03+.01/4. In `wide` allow the unknown central
  value anywhere in the joint range, and add `334` directly
  (assertion failure .03+.01/5, the short word needs a
  continuation). Adding `3343` instead forces the required
  deletion. .17+.01/6. Compare all possible larger first
  differences within 18 digits .03+.01/4.
* The older radius expansion `largest.survivors` at
  `[4.52174749163106,4.52174749178]` and
  `[4.521747491645695,4.521747491645697]` to depths 14 and 20
  hit the time limit (5.97+.04/6). Depths 9 and 12 instead
  left 13 and 56 words, .44+.01/5. The period and its reversal
  are not cyclically equal (.03+.01/4).
  Scan the former interval's vicinity within
  `[4.5217474914,4.5217474919]` at depth 10 for ternary entries
  using separate arm lengths 6–10. 45 hits including repeats,
  .26+.03/5. A diagnostic allowing any suffix label returned
  the same count (.26+.01/5). The verified entry uses only
  legal arms. Pilot junction tests with 27-digit radius and
  pad radius 14, .07+.01/5.
* Radius, phase and exact checks in [levels.py](levels.py) first
  took .28+.02/6 after [scope.py](scope.py) .57+.02/9.
  The 70-place test in [circles.py](circles.py) was unresolved
  with 112-digit hulls (.03+.02/5). Increase to 256 digits
  (.23+.01/5), successful. The first integrated entry run
  .89+.03/10 and table replay 8.65+.04/23 preceded the period
  and circle-chain additions.

## Periods

Check the lengths, rotations and matrix entries of the two end
periods, .03+.01/3 and .03+.01/4. Compare fixed head
derivatives at these cycles, .04+.01/3. For discovery only,
evaluate (11) at the limiting denominator using 113 decimal
digits. Pop the smallest estimated lower bound in a queue,
splitting the first arm if its prefix length is at most the
other plus 8, the other arm otherwise. Here the first arm is
the one with the shorter fixed head at the site of the maximum.
Use intermediate lengths $48+r$, stop on the first legal
completion or 3,000 pops. .20+.02/7. Check radius 16 at the
proposed bridges .39+.03/6. Trim one fixed period from each
end of the bridges, .04+.01/3.

With a rational bound and **all** alternatives retained, seven
more words remained across four residues, .60+.03/7. Their
junctions .36+.02/5 and order .10+.01/5 permit a better
choice at each of $r=1,5,21,22$. On the new choices .48+.01/7
gives unique leaves. Radii 16 and 23 on the four initial
periods per residue, 1.41+.02/6. The short-period search
grew the wider of two ranges first, ordered the queue by the
candidate lower height, and used 5,000 pops per period as a
limit. First 18-digit test .04+.01/3, search .09+.02/7.
Check for direct reduction of the short periods to the long
table .08+.02/4, store separately .08+.02/4. The two final
checkers have no such queue or pop limit.

* `short.py` took 3.01+.02/6. Caching only the same quadratic
  enclosures gave identical output .13+.01/4.
* `bridges.py` took .62+.04/10. First integrated run
  1.54+.03/10, including closure 9.14+.04/26.
* `controls.py` initially reversed the left part of the
  repeated word twice (.05+.02/9, assertion failure).
  Fix the independent test. Both sites of the 28 short and
  96 longer examples agree by direct continued fractions,
  and 172 damaged inputs rejected, 2.53+.02/9.

## Ordering the runs

At the four gap midpoints split conflicting pairs, look for
witnesses with up to three extra digits and a constant tail.
.10+.01/6. No extra digits needed. Compare least denominators
in the inner and outer intervals between runs up to 7,500,
.74+.03/6. In the final code the cap is 499. First test
.06+.02/8 missed the reflected run wrapping around 0.
Inspect both ends .07+.01/4. Joining the two groups gives
the exact pairing (.52+.01/8 at the rational average of the
endpoint enclosures, .52+.01/8 after rounding it down to
$10^{-7}$).

## Final replay

```sh
set -eo pipefail
d=research/2026-12-29-alternation
(ulimit -t 12; time python3 -BS "$d/entries.py" > "$d/checks.json")
(ulimit -t 29; time python3 -BS "$d/entries.py" --table --check)
(ulimit -t 9; time python3 -BS "$d/controls.py")
(ulimit -t 12; time python3 -BS "$d/entries.py" --check)
```

All returned zero, 2.73+.08, 9.57+.05, 1.88+.01 and 1.90+.01
respectively. [Checks](checks.json) include closure inputs, the
four endpoint computations, exact comparison counts and component
representatives. No measurement is used as a mathematical bound.

The open question for the target itself is whether the
[one-arm sets](chain.md) vary in every open subinterval.
All the thresholds for actual visits in this record are **above**
4.52. The marked and unmarked sets have different questions.
