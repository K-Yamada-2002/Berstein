# Endpoint checks

29–30 December 2026 UTC, working tree based on
`058c3bc3617b1f9f9115b090bbf09b81a2ccce14` with the separate
[driven](../2026-12-29-driven/experiments.md) work in progress.
No numerical dependence on the latter. Upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local user plus system CPU seconds / CPU limit. All Python
runs here use `python3 -BS`.

## Four large gaps

* Evaluated the rotated upper-right entries of `31312121` and
  `313121313111`, and maxima at all eight rotations of the first
  period repeated eight times between two runs of 50 twos, in
  floating point (.02+.01/4). Chose the displayed rotation.
* Use `examples.py` as in [the replay](README.md#再現).
  First output .57+.03/7, second .32+.01/6, identical.
  The additional checks rely on the earlier calculations in
  `2026-12-28-largest`, including their finite factor tests.
  Repeated `order.py` there (.36+.01/9, completed).

## The two-field example

The separate `verify-freiman-constant` experiment on interior
components suggested the left endpoint words. The gap itself
is from [EMM, (4)](https://arxiv.org/pdf/2611.27731#page=4).
No external scripts used. Used the Python helpers in the
four-gap proof with the following parameters.

* With lower bound 4.5212920725 and upper bound 4.5212921,
  run `survivors` at radii 10,12,14,15,17. Counts 1,2,1,3,4.
  Check the left witness via `verify_right` and compare 15-digit
  prefixes extended greedily upward using `BANS` and `THIRD`.
  .62+.01/5. The second arm did not give the required greedy
  bound. With 10-digit prefixes, test the first outward increase
  of either arm against the preceding 18 digits, prepared to
  extend by at most six more levels with a stop at 20 surviving
  nodes. All 21+23 tests closed immediately (.05+.01/9).
* Widen the window to upper bound 4.52129294702. At radius 14
  there are five rows. Take the smallest lower greedy bound
  from `BANS` on the upper four (.40+.01/5). Verify the two
  witnesses and repeat the upward changes at the new radius
  (.55+.03/9, 18+20 tests without any extension).
* `independent.py` first stopped at a wrong sign assumption in
  the radical check (.46+.02/6). Use `ends.algebraic` on each
  arm separately with radicands 49321 and 103037 and multipliers
  24 and 1 (.02+.01/4). Both coefficients are negative. Use
  the outer negative root instead. Generation .48+.01/6 and
  replay .48+.01/6, identical.

All three [replay commands](README.md#再現) passed again with
limit 7 each (.34+.01, .35+.02, .51+.01 respectively).
Analytical steps in the profile law and the arithmetic
nonconstancy still require mathematical review. The next issue
for the target is to exclude plateaus instead of describing
their possible endpoints.
