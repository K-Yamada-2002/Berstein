# Inputs and checks

29 December 2026 UTC. Base `76f31d0378844c0c9b8ce72a14a5dcc62cc2f333`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local CPU seconds are user plus system / per-process CPU limit.
Use Python 3 with assertions enabled at the repository root.

```sh
d=research/2026-12-29-alarms
(ulimit -t 6; time python3 -BS "$d/sites.py" | diff - "$d/sites.json")
(ulimit -t 9; time python3 -BS "$d/size.py" | diff - "$d/size.json")
```

The first check verifies the ordinary graph, the path extrema on
the two sides, the smaller list of two and the 22 hidden right
maxima, and the two ways through the avoiding graph, including
arbitrary additional copies of both periods. The second uses
the [pressure sign test](../2026-12-28-rational-variation/bounds.md)
and the second residual calculation on these 34 states, without
minimization. For each of the two exponents
use degree 23 and 170 iterations to obtain a candidate. The two
strict sign checks apply to the whole interval, independently
of convergence of that iteration.

First generation and check of `sites.json` 1.09+.05/7,
of `size.json` 2.43+.01/9. A separate endpoint check for the lower
threshold $b$ used the two orders of `LOW` with `endpoint` and
`eight.compare` (1.01+.04/5). Added the exchanged order to the
script, then ran the displayed commands (1.14+.02/6,
2.54+.01/9). All completed with identical files.
The finite inequalities supply inputs to the mathematical proofs.
They do not check the infinite counting arguments.

## Preliminary calculations

Use [positions.py](../2026-12-29-thresholds/positions.py) with
`table,tests=triggers()` and `g,links=occurrences()` as in
[sites.py](sites.py). Enumerate the 22 maxima above 4.31.
An initial display treated the active masks as a dense array
(1.40+.10/5, key error). Reading the dictionary and the 34 rows
separately took 1.05+.02/6. The display of all seven threshold
pairs in [eight.json](../2026-12-29-paths/eight.json) took
1.22+.03/5. The related exploration of smaller thresholds, using
the notation of [the two cores](../2026-12-29-conditional-heights/README.md),
was as follows.

* For each of thresholds 2 and 3, keep the full inward maximum,
  and split on the right by one digit until even the maximum passes
  or even the minimum fails. Use `allowed`, `FREE.tail` in both
  orientations and the bound 18 on additional digits (none reached).
  1.42+.05/6. This recovers the 30 conditions at $H_2$.
* In the ordinary graph write $A=11312112,B=21311231,C=112131123$.
  Use `Graph(0,bans).ceiling()`. Start by banning $2A3,2A2$ from
  8,11,13,22,27 and $2A11$ from 8,27. Also ban $32A$ from 32,
  $11B$ from 17 and $1B$ from 7,18,19. Add in order
  $(30,2A3),(17,C2),(8,2A12),(11,2A11)$. The respective ceilings
  with zero through four additions started
  4.31106841, 4.31106841, 4.31090568, 4.31090568, 4.31083635
  (.68+.05/6). From the four omit just the third, second or first,
  then repeat the last one without omissions (.71+.02/6).
  The first omission gives about 4.31086373, the other two return
  to 4.31106841. These were checks of noncentral heights only.
* With all 149 sites use `extremal` from all linked ends as in
  `sites.py`, in both directions, comparing all the maxima
  (1.06+.04/6). The 22 give 5 left failures and 0 right failures.
  Also form the avoiding graphs at 4.31, 4.3098, 4.308, 4.302,
  4.30, using possible starting vertices with just one hit on the
  last edge of each of the 22 paths. Comparing the maximum past
  to the largest possible one gave 1,1,1,4,5 differences
  (1.27+.04/6).
* Test overlaps among the 22 by matching labels and vertices at
  offsets 1 through 8. There were eight at 7, four at 8
  (1.30+.04/5). Inspect the two maximizing arms and their
  grafts among the first seven sites ordered by decreasing height
  (1.08+.04/6). The first lookup of `g.step` used the integer 2,
  giving a key error (1.25+.04/6). Repeated with string `"2"`
  and inspected both results of `endpoint` (1.06+.02/6).
  Follow four 2s from 16 and compute reachability to and from
  16 in the ordinary graph (1.06+.03/5). A preliminary polynomial
  sign test, same parameters on the ordinary rows of the cached
  Hazel `chart`, took 1.21+.02/6.

An independent question is how much of the loss in arm dimension
can be avoided by using both sides in an actual covering argument.
Small dimension loss alone need not preserve the sum interval.
