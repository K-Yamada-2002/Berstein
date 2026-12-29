# Discovery, replay and limitations

29 December 2026 UTC, started at `443542328f41d41fa0f630e4a5a6fd294cac20e4`,
finalized on `b63c7deadaedbdd33771f98162c311f18e084079`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` remained pinned.
Standard Python 3.12.2 for the final checks. All calculations local.
CPU seconds give user and system times divided by per-process limit.

## Replay

```sh
set -eo pipefail
d=research/2026-12-29-order
(ulimit -t 270; python3 -BS "$d/verify.py") | cmp - "$d/results.json"
python3 -BS "$d/joins.py" | cmp - "$d/joins.json"
```

The main check regenerates the upper bounds on branches, the
proposed shifts, their maximum and dimension brackets and the
second calculations. Each of the shorter separate calls below
can instead be used to inspect one stage.

## Discovery

Scratch programs under `work/order`. The certificate replays
do not import them. Unless stated, read balanced hulls through
length 16, shorten strict witnesses, start from the directly
forced list and solve the remaining conflicts by the frequency
order in `tree.py`. The initial floating-point screen used
Chebyshev interpolation on $[.2,.8]$ with six points, 32
steps for pruning, followed by seven points and 25 steps
in the secant estimates at leaves. Neither test proves the
claimed thresholds. The optional inspection used NumPy and
each run was a single Python call.

* `python3 -BS pilot.py 15` enumerated 101 strict witnesses
  including reflections, and counted minimal conflict covers
  up to 2,200 search visits (.58+.02/12). At length 20,
  `pilot.py 20 | head -5` reported 247 witnesses before the
  intentional pipe closure (broken pipe, no full count).
  Inspecting incidence components with `bad(21)` showed
  280 conflicts at $n=9$, all in one component (limit 6).
* `python3 -B solve.py 16 .6491 1800 6 7 8`,
  3.16+.07/18, stopped at the node cap for 8.
  `solve.py 16 .65065 1550 8 9 10`, 11.42+.06/12,
  excluded the short trial set for 8 and reached the cap
  for 9 and 10. `caps.py` recomputed maxima with 32 digits
  per arm (.20+.03/4 for this second batch). Of the first
  three nine-digit candidates only the lowest-scoring one
  stayed below the cap. The ten-digit trial exceeded it too.
  No classification at length ten.
* `solve.py 20 .65075 2010 9` (3.60+.04/13) reached the cap
  with a promising 60-state solution. The 63-state suggestion
  with a higher score had height about $4.10000086335$.
  The shorter `solve.py 16 .6507758 3800 9`,
  1.68+.03/12, gave nine surviving leaves before the additional
  height tests. Shorter orders used `solve.py 16 .1 650 3 4 5`
  (1.00+.03/12, capped at 5), `solve.py 16 .650275 2690 7 8`
  (.47+.02/12) and `solve.py 16 .1 330 1 2` (.11+.02/5).
  The last call at first had an indexing error from omitting
  the empty prefix of the empty initial ban list.
* Add conflicts at leaves from the largest lower bound over
  32-digit arms. `lazy.py 16 .6507758 2700 9` (2.51+.03/12)
  identified the two reflected solutions. `less.py 16 .6507574 2700 9`
  with height 4.09999 (4.35+.05/9) identified $S$.
  `lazy.py 16 .65076329 3010 9` took 6.01+.03/12 with 49
  candidate leaves. The leaf reporting addition initially failed
  due to BSD sed syntax. Rebuild using Python. `lea.py 16 .6507633 2500 9`
  took 6.36+.04/13 and showed both height levels.
  `sym.py 16 .6507633 1800 9` merging each cut with its reflection
  took .41+.03/8 with one candidate leaf.
* To locate the final brackets, use `fit.iterate` from
  `research/2026-12-20-fiber` on `models.graph(choice(k))`,
  degree 31 with secant starting at .5 and .68, up to 11
  updates or distance below $10^{-14}$ from eigenvalue 1.
  The ten estimates took .44+.09/8. The rounded figures only
  locate the 20 strict tests.

## Exact checks

```sh
python3 -BS "$d/tree.py" 1 2 3 4 5 6 7 8 S
python3 -BS "$d/tree.py" 9
python3 -BS "$d/tree.py" lower
python3 -BS "$d/winners.py"
```

* 13.52+.08/17, 64.11+.27/108, 81.22+.32/128 and
  13.93+.07/49 respectively, exit zero. 4,052 visits over the
  11 cases. The unconditioned nine-digit comparison at 4.1
  used 29 additional conflicts, the symmetric one six and
  the stricter height comparison 53. A preliminary timing
  test on `choice(9)` at .6508 took 1.02+.02/8 for three
  calls each at degrees 11 and 16. The preliminary height
  checks only took .25+.02/5.
* Call `verify.combined` on the four sets of output lines.
  Initially requiring all stored data identical at 5 and 6
  was too strong. The different suffix presentations give
  different orderings of the individual pressure polynomials.
  Compare their full minimal bans, counts, height and bracket
  instead. The second checks succeeded in 22.17+.05/51,
  including both direct word graphs at order 9, each with
  4,384 vertices and 12,166 edges. Their maximum enclosures
  have width $2\cdot10^{-30}$.
* An exploratory assertion that all paths could append twos
  directly failed because not every path may read `22`.
  A bounded connector suffices. The first `joins.py` check
  took .23+.02/7, adding the reflected graph .29+.01/6,
  then the final containment comparisons .28+.01/7, with
  an identical repeat.
* Full replay via `verify.py` (185.77+.42/270, elapsed 188).
  The optional priority change reported a permissions warning,
  the check completed, and `cmp` matched the file byte for byte.
  SHA-256 `da6aeb47db1737674ff524aa442205434520cb3b8d3e7f61773a88d309b87e8e`.

## Open

Does one of these backgrounds satisfy (H)? What happens inside
the remaining transition between the symmetric plateau and the
asymmetric plateau? No conclusion for the shape of the optimizer
at order ten or in the unbounded problem.
