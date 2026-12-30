# Computation record

30 December 2026 UTC. Base `54963a8bfd7e3f472ae58aefdf2c10865eb380cf`.
Only local Python with the standard library. No changes to the pin,
registry or figure. CPU times below are user plus system in seconds.
The small scripts named under `work` were scratch calculations. The
two checked scripts here are independent of them.

## Discovery

The starting point was testing the lower chart for ordered prefixes
in `work/overhang`. At a designated `31*2`, start the left arm
with `13`, the right with `2` and follow alternating extrema.
Discard a word if the lower bound at any marked position exceeds
the cutoff, bounding unused tails by $[1/4,4/5]$. Use the word and
its reversal. The following records identify pilot parameters
for avoiding a repeat of the search.

* Forbidding `3131,1313` gave 4.207... on the first probe
  (.03+.01/3). It used the wrong parity after `2`. Switching to
  the parity of each whole initial word gave 4.12409869...,
  then 4.12410213... with `32313,31323` added. With `131` in place
  of the two original words the score was 4.12591525..., and
  adding `31322,22313` gave 4.12592192... (.03+.00/4).
* Further starts used `3131,2131,31322,31323` and reversals.
  Extend to 95 digits each, inspect 34 following digits with
  centers at least 50 digits from the ends. The two uncorrected
  candidates without and with `131` had competitors above 4.17
  (.02+.00/5). Add a shortest word with 1 to 24 digits either
  side, breaking ties by smaller longer arm and then lexical
  order. With cutoff at least 4.127 a 16-step trial reached
  4.12604231... (.07+.00/5). A 54-step trial at 4.12605 reached
  4.12604256... and repeatedly chose the same exclusion
  across the center (.39+.01/5). The two separate extrema did
  not see this exclusion.
* `env PYTHONPATH=research/2026-12-30-overhang python3 -BS work/overhang/core3132.py 4.12605`
  used both arms at once. The script took 123 digits per arm,
  summed with 44-digit truncation, searched at most 8192 prefix
  pairs per iteration and at most 55 iterations. It split a shorter
  arm when the greedy joint extension contained a prohibited factor.
  With up to 31 digits on either side, the 4.12605 run could
  not exclude another competitor by this cutoff (.22+.01/5).
  With argument `4.12604` (.1e-12 tolerance on the score)
  it stopped with 114 listed words including repetitions
  (1.49+.01/5). Almost equal peaks at distance five suggested
  testing the two ends of the palindrome together. Comparing the
  central block, the period of length 23, its two peaks and the
  symmetric exteriors by integer continuants distinguished a
  smaller one-core example. These short inspections were not timed.
* Scan left words of length six and the greedy right arm using
  the first 8 to 114 listed words (.25+.01/6). After adjoining
  the forced prefix, 62 entries already gave the indicated
  right minimum (.09+.01/6). Check all direct costs (.03+.02/6).
  Test first differences at the candidate arm and depth-6
  through depth-13 alternatives (.08+.01/6). Delete each pair
  in order when its removal preserves a six-digit cost above
  4.126043 and a block within eight more digits of each attempted
  first difference. This left 13 direct tests (.04+.01/5).
* For the maximum exit below the periodic arm, inspect `V`
  followed by `312,311,32,33,31,313,313313` and 90 more greedy
  digits (.07+.01/6). An initial repair used an incompatible
  artificial preceding `3` followed by `2313313` (.04+.01/6).
  Checking this past and three alternatives (.08+.01/6)
  identified the cross-cut error. Restart with just `3` and
  `V312`, up to 160 greedy digits and 27 exclusions, using
  1 to 24 digits on each side at cutoff 4.126043 (.07+.00/6).
  Four exclusions sufficed. Check periods 1 to 14 and offsets
  18 to 31 (.06+.01/6), then first differences and estimates of
  the first five lengths (.07+.01/6). Test competitor windows of
  radii 8, 10 and 12 on 1, 2, 3, 5 cores (.06+.01/6).
  The lower bound on core spacing was checked directly
  (.03+.01/4). These searches suggested the formulas only.

## Exact checks

Use the commands in [the statement](README.md). Initial
`threshold.py` .05+.02/4, `links.py` .04+.01/5.
After adding the spacing and reversal checks, tightening the
derivative check and shortening one reported fraction, generation
took .03+.01/5 and .04+.00/5. The scripts use rational endpoints
or exact arithmetic with $\sqrt{2805}$. They do not take a
floating-point target as proof input. [The argument](proof.md)
explains how the short calculations apply to all chain lengths
and both infinite cases.

Can all heights of the two restricted
spectra in section 6 be obtained? The ordering of the constrained
minima alone does not cover any nontrivial interval.
The two output comparisons passed on replay (.03+.01/5 and .03+.00/5).
