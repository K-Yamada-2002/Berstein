# Search record

30 December 2026 UTC, base `e30d9595cdf381f5eb113e019e55f92514dd0a4f`.
Pinned `upstream` `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The strict cover is unchanged at `ad6ea257f4299a2ea3336c61b452e50c2903ddca`
([two prior replays](../2026-12-28-projective/experiments.md#status)).
The four-digit pressure code is from `61f9cbe07c05c57eba1f0789087d854d7515a124`,
the first-improvement search from `fc56adec37e9cfc4bdd098616e43efd81accc111`.
This section records local exploratory runs. Temporary files below
are in `work/interiors`, the proof needs only the files in the
[reproduction command](README.md) and the prior results cited there.
Times are approximate user + system CPU seconds per invocation,
followed by the per-process limit. No negative search is used as a
mathematical exclusion.

## The two projection radii

* Floats for the all-2 chart at ratio .96, normalized heights
  .65, .8 and .96 (.03+.01/5), row inspection 792 through 815
  (.02+.01/3), and central $X=\pm.18$ with denominator for
  `2222` (.01+.01/3). `python3 -BS projection.py` passed twice
  (.03+.02/4, .03+.01/4 after removing a redundant float test).
* Looked at displacements starting with 1 or 3 (.01+.01/3).
  `python3 -BS work/interiors/quot.py` compared float hulls up to
  depth 6 for ratios to 1, with first deviation from `22`
  (.28+.02/7). No visible hole, inconclusive for actual coverage.
* Temporary `python3 -BS work/interiors/sides.py` used
  $\alpha\simeq.41421356$ and $.35355339$ with $Q$ padding
  $.000008$. Try pairs of maximum length 1 through 5. Keep a
  proposed interval only when it covers a current gap.
  Both signs filled by lengths 4 and 3 respectively (.13+.03/12).
  Exact proposal reduction using `collect` at tolerances
  $10^j/10^{12}$, $2\le j\le7$ gave 13+13 rows for $j=2$ through
  5, 14+14 for 6, no conclusion for 7 (.43+.02/6).
  The stored [28 proposals](moves.txt) use 6.
  `python3 -BS sides.py` passed (.06+.01/5). Verified the order
  of the selected intervals against the input (.05+.01/4).
  [Independent endpoint replay](inspect_sides.py) passed
  1,792 tests (.45+.03/6).

## Splits

The looser strict cuts in [wide.py](wide.py) passed (.07+.02/5,
.07+.01/4). Preliminary `python3 -BS work/interiors/up.py`
inspected numerical extrema with order and preliminary exclusions
(.04+.01/4). For the ordered cuts the temporary proposer used the
part of [check.cpp](../2026-12-28-bands/check.cpp) before the
threshold constants. Extend the alphabet and both digit loops
to 4, order minimum-first trials as $5-j$, use $[.200,.834]$,
bound digits at least 3 and prepend 4 first in the past tree.
Use the first viable 128-digit prefix, cyclic guard 32, additional
depth 16. Emit recipes for three splits.

```sh
w=work/interiors
python3 -BS "$w/newcut.py" > "$w/f.cpp"
clang++ -Wall -Wextra -O2 -std=c++17 "$w/f.cpp" -o "$w/f"
# l and h in units of 10^(-18), m the maximum past length
"$w/f" "$l" "$h" "$m"
```

One compile (.36+.33/12, unused constant). Exploratory calls used
the following ranges. A pass means every past resolved in the
proposer. Only the separately checked exits enter the proof.

* $[4.521,4.5217300001]$, $m=15$, passed (under .01/6).
  Lower 4.520780005, $m=5$, upper 4.521739130434782608, 4.5218,
  4.522116402116402, 4.5222 and 4.523 passed. With upper 4.5245,
  4.526 or 4.528 unresolved (about .00/3 each).
* Bisect while keeping the same proposed output ($m=2$, resolution
  $10^{-18}$) varying the lower end in $[4.52,4.521]$ with upper
  4.523, or upper in $[4.523,4.526]$ with lower 4.521.
  Unchanged down to 4.520780004041955232 and up to
  4.523062121216689871 (.11+.16/7).
* Width $.0001$ starting at $4.52+j\cdot.0001$, $30\le j\le85$
  with $m=12$, passed for 30, 39 through 41 and 51 through 85
  (.07+.08/8). With $m=10$ also tested $[4.523,4.5231]$,
  $[x,x+10^{-9}]$ at 4.5235 and 4.5242, $[4.52525,4.52799]$
  and $[4.5254,4.528]$. Only the first and the band ending at
  4.52799 passed.
* $[4.52079,4.523]$, $[4.523,4.5231]$, $[4.5251,4.528]$,
  $[4.5239,4.5242]$, $[4.52525,4.5277]$, with $m=1,2,5,8,6$.
  Third and fifth unresolved. Bisected the third at $m=8$ using
  units of $10^{-5}$, initially four leaves (.03+.03/9).
  The six final bands use $m=8$ with $10^{-17}$ added to each
  upper end. The full trees are stored as [exits.txt](exits.txt).
  [ordered.py](ordered.py) verifies the listed bands, not a
  claim of optimal extent. It passed (.09+.01/8).

## Rechecks and pending questions

The four JSON comparisons in [README.md](README.md) passed under
5 CPU seconds each (wide .06+.01, projection .03+.01, sides
.05+.00, ordered .09+.00). The proof of the ordinary boundary
lower bound invokes Theorems 1.1 and 1.2 of
[Erazo, Matheus and Moreira](https://arxiv.org/pdf/2611.27731#page=3).
It does not assume an arbitrary fixed central block persists under
changes of either infinite tail. The upper box bound and density
are independent of those two theorems.
Can the projection step be established below 4.1 in an admissible
background? Can the lower endpoint of the interval component
through 4.52 be reached by a finite cover? Neither is settled here.
