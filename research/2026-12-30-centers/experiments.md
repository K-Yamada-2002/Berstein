# Verification and exploratory steps

30 December 2026 UTC. Base
`b62634e3049466455026e6afaaf207a6b84dc408`. Read-only upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged. Python
3.12 standard library. CPU times below give user plus system
seconds and the limit after a slash. Independent of the
ordinary table calculation.

Use the [two previous graphs](../2026-12-30-duality/graph.py),
[greedy paths and cycles](../2026-12-30-unique/anchors.py),
[ratio comparisons](../2026-12-30-unique/entry.py) and
[synchronized words](../2026-12-30-unique/routes.txt).
The only numerical point needed as input comes from the
[previous rational test](../2026-12-30-unique/lock.py).

## Search choices

These are diagnostics in `work/alt-centers`. Commands use
`python3 -BS` with `PYTHONPATH` including this directory and
the centers, unique, chambers and duality directories under
`research/` of 30 December. The exact files below supersede
these floating searches.

* `saddle.py`. At the rational starting point, split the wider
  hull in a product until the sign is strict to tolerance
  $10^{-15}$, with caps 4,000 nodes and width $10^{-14}$.
  Take the 17 smallest absolute vertical errors and enumerate
  ordered alternating quadruples. Also inspect the vertices
  from the closest 16 affine equations by absolute residual.
  Two graphs .13+.03/6. The first description used 86 leaves
  per graph. Confirm in floating arithmetic the proposed
  six facets, the other signs and the positivity of the
  multipliers using the closest 22 (.13+.01/5).
  The [entry paths](component.json) were then read with
  `endpoint` (.12+.01/5).
* Search equal sums at B,B and A,A using the same integer
  partitions as [the earlier selection](../2026-12-30-unique/selection.md).
  Direct enumeration of competitors for each tied pair
  exceeded the 5 second cap (4.92+.09). Switch to sorted
  lower and upper sums of all ordered products. For an
  endpoint interval $[a,b]$ retain the case in which the
  number of lower ends at most $b$ minus the number of
  upper ends strictly below $a$ equals 2, for the two
  exchanged products. At cuts 5 for B and 32 for A,
  .17+.01/5. Repeat including diagonal tests with count
  1 (.16+.01/5). Search for pairs ending with A at B,B with
  cuts from 7 to 60 stopping at first success (7 for cp35,
  10 for nine, .11+.02/5). A common cutoff 10 gives both
  endpoint directions on both graphs (.12+.01/5).
  [The tie test](ties.py) revisits each other product
  explicitly and records the margins.
* The distinct rational endpoint investigations using
  `rtest.py` concern conjugation, not a premise of the
  center calculation.

## Exact tests

Initial [component](component.py) run .09+.02/6,
[tie test](ties.py) .13+.02/6 and component repeat to save
the record .08+.01/6, byte-identical. A depth-first search
in the independent error control stopped at its cap of
15,000 nodes (.47+.03/6). Replacing the stack by a priority
queue on the smallest lower bound needed only 542 and 539
nodes, .27+.01/6 including four negative controls and 240
arithmetic checks (seed 166). Those controls use incorrect
alternating indices, incorrectly indexed faces, a wrong
field and an incorrect tie. The outward bound checks use
positive and negative rationals with numerators and
denominators of magnitude at most 10,000.

Final replay, all successful (.12+.04/6, .16+.01/6,
.29+.02/6).

```sh
set -eo pipefail
d=research/2026-12-30-centers
for n in component ties
do
  (ulimit -t 6; /usr/bin/time -p python3 -BS "$d/$n.py" | cmp - "$d/$n.json")
done
(ulimit -t 6; /usr/bin/time -p python3 -BS "$d/controls.py")
```

The search over all centers at one resolution in
[the criterion](criterion.md) is a termination argument.
No enumeration of very fine scales is claimed or required.
Whether the centers accumulate at zero remains open.
