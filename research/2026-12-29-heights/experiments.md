# Data selection and replay

29 December 2026 UTC. Source `44cb35ee8f19e7873bb924763ccf895d41ceeacf`,
unchanged upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
All work was local with one process per test, using CPython
3.12 or C++17. Times below are approximate CPU seconds and
limits follow slashes.

## Finite verification

From the root run

```sh
set -e
d=research/2026-12-29-heights
mkdir -p work/heights
(ulimit -t 25; python3 -BS "$d/joins.py" > work/heights/check.json)
cmp work/heights/check.json "$d/verification.json"
(ulimit -t 25; PYTHONHASHSEED=211 python3 -BS "$d/joins.py" > work/heights/hash.json)
cmp work/heights/hash.json "$d/verification.json"
```

Both passed with equal output at 6.70 and 6.93 seconds.
Output SHA-256 `1d219b6d56aa15c8d0651923aa1e237a1eb6ecef61dabbe0380cd4b0f77c002d`.
The plan digest covers every rational, common prefix choice,
orientation, separator list and both signed middle words.
The [checker](joins.py) regenerates the plan deterministically
from [the original inputs](../2026-12-28-language/dual.py) and
[the 21 additional rows](changes.txt). It checks the exact
target list and tests the new rows in the same loop as every
other one. The 21 rows are needed only for the particular
ordinary seam choices here. No earlier certificate is changed.

## Discovery

Scratch script names below refer to `work/heights`. The following
runs all completed except for one corrected recursion error.
The finite checker does not execute the discovery programs.

* A `python3 -BS` inspection checked the input tags, stem
  lengths and four sample rows, .10/5. `pilot.py` tried each
  one-letter repetition until both stems had length at least
  31, both orientations and separators 1, 2, 3, using the
  first 15 sites and guard $1/10000$. It returned 11,487
  passes with at least two separators and 21 unresolved,
  3.18/20. `single.py` distinguished 13 with one available
  separator and 8 with none, 3.27/15. `filter.py` extracted
  the 21 targets with both input rows and their stems, 3.39/12.
  A stem started with `23` in every case.
* Used a disposable derived copy of the [earlier bounded
  search](../../theory/verified/2026-12-27-rational-extension/below/find.cpp)
  omitting `23` from both initial lists. Compiled via
  `clang++ -std=c++17 -Wall -Wextra -O3 no23.cpp -o no23`,
  1.41/15. Ran `no23 --goals` with numerator and denominator
  pairs for the 21 levels, returning 11 choices in 980,971
  total visits, .33/10. The three per-root state budgets were
  1,200, 14,000 and 48,000. Only the emitted rows are used.
* `roots.py` enumerated alternate starts by advancing the
  larger ternary interval whenever the summed interval strictly
  straddled the target after subtracting 3. Discard a start
  beginning in `23` on either stream. At the first stage
  with both lengths at least 6 require the guard $1/10000$
  at the original seam and at two ordinary choices in some
  orientation with arbitrary exterior. Retain up to 36 sorted
  unoriented pairs per target. The first version reversed the
  second width in the comparison, hitting the Python recursion
  limit in .16/8. Corrected to compare positive widths. This
  gave 48 pairs for the ten targets, .07/8. Ran
  `no23 --extraY` on these starts to obtain 8 more rows,
  620,816 visits, .26/7. Repeated at length 8 on the last
  two targets $943/226,733/174$, 15 starts, .06/5.
  Both passed in 313,177 visits, .11/6.
* Preliminary tests of the 21 guards and of the conjugacy,
  first digit and product checks took .04/6 and .04/5.
  Concatenated the three data files in discovery order.
  The combined `joins.py` before adding the Farey examples and
  strengthening the assertions took 6.68/30. A direct matrix
  check on the eight Farey examples used .05/5. The final
  replays are above.

The computation establishes the hypotheses for the
[analytic count](windows.md). The minimum exponent gain in
the renewal estimate is positive by finiteness and is not
evaluated explicitly. A next question is which other rational
marks admit the sharper cross-determinant-one construction,
or a common interval in place of many individual heights.
