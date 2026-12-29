# Centred projections with an extremal second tail

29 December 2026 UTC. Source `c55857b54470ed6a337e40c98987b77c62269867`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Times below are user + system / CPU limit in seconds. The analytic
test uses the prior [transfer lemma](../2026-12-21-transfer/README.md).
The excluded band uses only the graph, the two small local
checkers and the exact loop identities.

## Locating the example

These bounded diagnostics used floating point, not input to the
proof. Temporary names below are under `work/dilation`.
Load `graph(words("cp35"))` from `2026-12-20-levels/levels.py`
(.04+.02/3). For minima alternate largest and smallest allowed
digits until the pair (state, parity) repeats. From vertex 75
the minimum begins `311` and then repeats `132311`. Exactly
0,90,91,103,127 start on a cycle of the minimum procedure,
with periods `323111,3133,3331,311132,113231`, matrix traces
102,53,53,102,102 respectively (.05+.03/3 and .05+.02/3).

A preliminary `python3 -BS edge.py tol` used both arms at
75 and both shapes at $\alpha$. Enclose each tail by 52
successor sweeps starting from $[.25,.8]$, then split until
projected width below `tol`. For either relative sign and either
second extreme, test 65 coefficients $36^{i/64}$ on pairs
near the center. An initial matrix order mistake at .002
(.10+.02/4) and sorting by the opposite endpoint in one
direction at .001 (.23+.01/4) invalidate those two diagnostics.
Rerun with .0004 (.89+.03/4), giving, e.g., a possible limit
near .000131 on the negative half width at coefficient
$36^{21/64}$. No bound is inferred from that observation.

The search then switched the second shape to the reversed
periodic past matching each minimum. For each $t,e$ test
`X+tY+e=0` for the two centered projections, splitting a
longer projected arm and discarding disjoint rectangles.
The cell with the most recent digit choice was tried first.
A visit cap on intersecting rectangles gives no decision.

* `python3 -BS edgesearch.py 10 10 35 127` (.11+.03/5).
  For each cycle set $t_0=1.001\eta(-\min X)/g$ with
  $\eta$ the period multiplier and $g$ the least displacement
  on first departure. Use $t=t_0\eta^{-k/35}$ for $0\le k<35$
  and $e=.1/10^l$ for $l=1,\ldots,10$. Keep only earlier
  apparent exclusions at the next error. None left at $l=2$.
* Test all 115 such ratios for vertices 0 and 90 at
  $l=2,3,4,6,9$, cap 104 (.33+.02/5). The first vertex gave
  candidates at $l=3$ near 202 and 219. Also use 93 ratios,
  all five vertices, $e=.009\alpha^{4l}$ for $l=1,2,3,4,6$,
  cap 97 (.59+.03/6).
* At 0 test integers 194 through 235 by threes, errors
  $10^{-u/12}$ for $12\le u\le113$, cap 101 (.40+.03/4).
  Then use 200 through 226 by twos and $u\cdot10^{-6}$ for
  $1\le u<100$, cap 70 (.29+.02/4). Test 221 to 226.9 by
  tenths with $5u\cdot10^{-l-2}$ for $1\le u<20$ and
  $l=5,6,7,8$, cap 55 (.66+.01/5). None detected there.
* Test 225.5 through 226.7 by tenths at $u\cdot10^{-6}$
  for $11\le u\le107$, cap 70 (.25+.02/4). Then 225.5,225.8,
  225.9,226,226.1,226.2 with $u\cdot10^{-8}$ from 5900
  through 6299 by threes, cap 91 (.20+.02/4). Selected 226
  and $61\cdot10^{-6}$ for exact tests.

## Exact separation

The initial `obstacle.py` with the two periodic shapes and box
$226\pm.01$, $(6100\pm1)10^{-8}$ took .10+.03/5.
With the same half widths test 6023,6100,6099,6101,6102 at 226,
9300 at 218 and 6100 at 225.9 (.12+.01/5).
Try the five ratio ranges with endpoints in tenths
(2255,2262), (2257,2262), (2256,2260), (2258,2261), (2259,2261)
and errors in units of $10^{-8}$ centered at 6100 with half
widths 1,10,20,5 (.14+.01/5). A failed attempt yields no
classification. The last range with half width 5 passed
(.10+.01/5 on replay). Enlarge the first shape about
$\alpha$ with half width $10^{-k}$ for $k=8$ down to 3,
replacing `node` by the current enclosure (.15+.03/5).
The last three trials were inconclusive. Use $k=6$.
The suffix states were checked by listing live proper
prefixes in sorted order (.13+.02/4).

```sh
d=research/2026-12-29-dilation
(ulimit -t 5; time python3 -BS "$d/obstacle.py" > "$d/obstacle.json")
(ulimit -t 5; time python3 -BS "$d/obstacle.py" | diff - "$d/obstacle.json")
(ulimit -t 6; time python3 -BS "$d/direct.py")
```

.10+.02/5, .10+.01/5, identical output. Direct checker first
stopped on a reversed bound (.02+.01/6). Corrected greedy parity
to include the fixed prefix. Both runs .04+.01/6, 45 leaves.
These checks are complete. The question of positive radius
for the [endpoint condition](criterion.md) is open.
