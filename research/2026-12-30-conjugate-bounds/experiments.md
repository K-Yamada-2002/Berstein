# Replays and search bounds

30 December 2026 UTC. Source tree
`4459793365041fdef5b0c92999afefae889a1bac`, upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. The work in the
sibling `2026-12-29-driven` directory is separate. These calculations
do not depend on its result. CPU figures below are user plus
system, in seconds, with an explicit per-command CPU cap.
Disposable experiments used `work/conjugate-bounds`.

## Fixed-height test

The [arithmetic test](arithmetic.md) was first exercised on the
seven nonperiodic ends in the [four largest gaps](../2026-12-28-largest/README.md)
above 4.52. Then seven endpoints of [the November tests](../2026-11-23-below-4p1-gaps/README.md)
were included. For the last three keys `4.08053R`, `4.08063R` and
`4.08063L3` use the right end of gap 1, right end of gap 2 and
left end of gap 3 in the first exact endpoint table. The other
four keys refer to the table of numerical leads. Input strings
are in [ties.py](ties.py). All values are rederived from the
digits. This tests pairs with **quadratic** exterior arms at the
given heights. It does not test the exclusion of the gaps.

The script checks 27,152 ratios from (3). The only cases with
candidates are as follows. Each has two algebraic branches and
one is discarded by $U\le1$. All three heights are between 3.9
and 4.1, so the alphabet is ternary and the maximum digit is
3. Use all middle products of the surviving denominator and
parity. At each such product test the range of both exterior
fractions, then the actual heights at the first 96 positions
on either side. Four products exceed the height somewhere.
The remaining three give the exact previously recorded words,
up to choosing the other peak. Use the linked earlier verification
for their infinite maxima.

|Key|Sign|Continuant|Middle|Peak distance|
|---|---:|---:|---|---:|
|3.95155L|$-1$|30|`21212`|6|
|4.0601L|$-1$|1|`1`|2|
|4.0601R|$+1$|58|`3223`|5|

The largest coefficient in this test occurs for `4.0601R`.
To identify small divisors and propose the prime list for this
coefficient we computed the polynomial of $Z$ from the displayed
tie. A local SageMath 10.2 call first stopped on a cache permission
error. The approved retry with a cap of 18 used 1.58+0.36
and gave the factors of 3330972472085885650 and
184709207627013315336527. A further call using a local cache
(cap 11, 3.32+0.68) proposed order witnesses. The final script
checks the factors by multiplication, trial division of each
small prime and a full multiplicative order witness for
51501515727258367. It needs no Sage installation.
The exact test used 0.27+0.01 / 6 and agreed with the earlier
run including the middle products (0.36+0.02 / 6).

## Exhaustion over leading coefficients

Both signs, heights from 4.1 through 4.32, alphabet 1 through 3.
These are counting tests for quadratic heights with nonzero trace
and eventually periodic arms. They are not the general search
for any disjointness of the two survivor sets.

* The initial Python prototype with $A_b\le100$ obtained
  20,661 and 21,320 roots in range, then 26 and 62 arm pairs
  (+ and −). With the arm tests the two runs cost 2.48+0.01 / 15
  and 1.63+0.01 / 10. The first draft allowed just short binary
  exits into all twos. This left the lower switch for the two
  `21` tails at $A_b=46$ without a proof. A `3` in the switch
  words was allowed next.
* The C++ test with Apple Clang 21 and undefined-behavior
  checking compiled in 0.59+0.38 / 15. At $A_b\le100$,
  0.13+0.01 / 6, it agreed with the prototype counts. The
  test at $A_b\le256$ gave 71 and 158 pairs in 1.72+0.00 / 10.
  At $A_b\le512$, 14.32+0.02 / 32, it gave the counts of
  [the proof](sweep.md#removing-the-surviving-candidates).
* A diagnostic script at 512 using short switches containing 3
  left the case of `113` with middle `1132311` and $A_b=127$
  undecided, in addition to the two pairs for which a comparison
  of the amounts was needed. Trying words in order of increasing
  length 1 through 4 at the complete-period cut gave `2311` at
  length 4. The mixed list in [exits.py](exits.py) also allows
  both directions of change at every arm. The final test covers
  all phases of the old period, all windows meeting a switch,
  and compares the asymmetric shifts with trace and size bounds.
  It also checks the unmodified word at every position, regardless
  of its use in the change. The finite actions, all distinct
  polynomials and the two representations for each repeated
  height are summarized in [exits.json](exits.json).
* GNU 14.2.0 at `-O3 -Wall -Wextra -std=c++17` compiled in
  0.53+0.41 / 16 using the local SDK 13.3 wrapper. The linker
  warned of libstdc++ built for a newer target. The run completed
  in 9.37+0.03 / 31 with the same six counts for each sign and
  identical output by `cmp`. The two packages share the same C++
  source. The final table build on the Clang output took
  0.38+0.03 / 6 and the summary and table check on the GNU output
  took 0.23+0.00 / 6.
* A smaller [Python cross-check](cross.py) forms all ternary
  products through denominator $100^2$, uses the full content
  in (14), checks $b$ via $U+\sigma/(s^2U)$ on directed
  rational intervals and reads the 64 digits by comparing with
  candidate cylinder boundaries. It uses (15) as well.
  The stream restricted to coefficients at most 100 matched
  exactly, 88 rows in 8.14+0.04 / 18.

Reproduce with the commands in [README](README.md#再現).
The two lines on standard error from the C++ executable are the
coefficient cap, sign, bases, primitive candidates, roots, middle
words, first-arm passes and both-arm passes. The proof includes
the arithmetic bounds independently of the small Python replay.
The use of smoothing for positive lower density is separate from
the enumeration and accumulation proof. No theorem about all
coefficient sizes or interiors has been inferred from these tests.
