# Four restricted stationary gaps

29 December 2026 UTC. Base `aecb819008a992dc42855e7bdae29c641dd36bd8`,
pinned source `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Only local single-process checks. Times below are user + system / CPU cap,
all in seconds. The checks import the same 34 ordinary vertices, mask
and continued fraction enclosures as [the entrance calculations](../2026-12-29-entrances/).
No fixed entrance, no independent eleven rules.

## Replay

```sh
d=research/2026-12-29-passive
(ulimit -t 8; python3 -BS "$d/verify.py")
```

Completed. The print-only run (`--print`, .71+.04/9) produced
[the saved values](checked.json). Exact replay .70+.02/8 matched
including counts, words, witnesses and both endpoints. Per arm we
also apply the first 160 numerator/denominator steps as integer
matrices to the interval $[0,1]$. Each sum lies strictly between
the recorded adjacent multiples of $10^{-48}$.
`models.py` uses the base graph, `right.py` checks the four finite
sets of necessary constraints and the periodic joins, `one.py`
checks all one-ban candidates. Assertions are required.

## Exploratory work

The following were local pilots under `work/passive` with `python3 -BS`.
The final scripts above supersede them. These estimates and interrupted
explorations play no part in the proof.

* `eight.build` for inactive-only paths with the old eleven rules:
  27/59 before stationary trimming, high 3-edges for 4.3 only at
  ordinary vertices 0 and 7 (.54+.04/6). `charts.py 4.1 4.2 4.3
  4.25 4.28 4.29 4.301` (.82+.04/9) used bilinear transitions,
  choosing the larger derivative at 1/2. 24/56 trim. For 4.1 and
  4.3 the 56 and 51 reachable chart sets pruned to empty. 4.28 and
  4.301 also empty. 268/310 and 203/236 survived at 4.2 and 4.25,
  with no interval conclusion. 4.29 exceeded 32,000, UNKNOWN.
  Edge recheck .53+.03/8. `threshold.py 4.1 4.3 4.28 4.301 4.29`
  first 33 lines only (.61+.04/6). Inspected paths of short high
  words (.56+.03/7) and 456 return loops (.79+.04/7). Short returns
  can give spurious common factors.
* `active.py` (renamed `altered.py`) tested the first run length
  violating the target with `6:13`, `7:3`, `6:1`, `31213`, `3113`
  or both high words, 1.08+.04/9. A module name collision (.06+.02/7)
  was fixed before the next ceiling comparison (.64+.02/7).
  Full and six variants at 4.3 (.82+.02/8) gave a nonempty
  2750/3464 unrestricted chart test versus empty in the five-digit
  pair model. Extremal tests on $P_0,R_5,B_5$ and $B_5$ with
  `32:32313` (.65+.03/7). `levels.py` (.68+.04/7) showed secondary
  marks in apparent endpoints. `survivor.py 0 1 2 3` (3.13+.05/20)
  tried up to 21 rounds of cuts based on a provisional minimum.
* `back.py 0 1 2 3` (5.70+.04/27) with 4.112958, 4.300129159,
  4.3000744358, 4.30007443954 (in `CASES` order) gave isolated high
  marks for tests 0 and 3. `t2.py 1 2` (11.94+.09/29) with
  4.30012915617 and 4.300074435714 did not settle the other two.
  `bridge.py` .67+.04/8, `equal.py` .79+.04/5 and `both.py`
  1.10+.04/7 inspected paired marks including 92-digit estimates.
  `allcases.py` 2.27+.05/7 failed to match unnecessarily long
  prefixes (6166/12698). `near.py` .57+.04/8 used one outer
  prefix and the whole palindrome. Reachability checks with and
  without resetting (.82+.04/8, .57+.02/6, .76+.03/5) exposed five
  additional live vertices outside the component of repeated twos.
  A local test took radius 60 about offsets up to 73, with 146 digits
  per arm (.82+.05/6). The `shortest.evaluate` pilot encountered its
  own 4.2 assertion (.60+.05/10), then an adapted extremum check
  completed (.77+.05/10). `right.py` preliminary generation
  .71+.05/18. Free lower bounds on the old words .63+.06/6.
* Ternary splits through radius 8 against [4.29996901,4.30007444]
  and 4.3 alone (.53+.03/5) left 194 and 32 pairs respectively
  modulo reflection, with no subshift constraints. Stationary
  comparison of all four cases (.58+.04/5). Returns of length
  at most seven after a high word of $P_0$ (772/748 choices,
  .98+.06/6) still left `331` and `31:1` as possible common bans.
  Tested `33`, `331`, `31:1` and five other bans (.55+.04/5).
  Shortest returns omitting `331` and `33` in their respective
  models (.54+.02/5) supplied the missing witnesses. First exact
  one-ban assertion (.53+.03/5) exposed a missing maximal factor
  `131`. Printed all intersections and ceilings (.56+.03/5),
  corrected the list, passed .53+.02/5. The final run also checks
  that a high completion cannot conceal a forbidden state completion
  at the same position.

Still open: construct a closed central cover when a non-active
edge or a path through it is removed, or give another entrance
using the low components. No stationary gap here excludes a point
of the unrestricted spectrum.
