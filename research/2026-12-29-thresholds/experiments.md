# Checks and exploratory runs

29 December 2026 UTC. Base `9d90c15b554d6c1667240a3e0c4c3d8f0ff2c315`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The ongoing two-core test is independent of these computations.
All local CPU figures below are user+system seconds / per-process limit.
The mathematical inputs for the search above the old table are
the [ordinary graph](../2026-12-29-paths/reader.py),
the [list of stems](../2026-12-29-entrances/roots.txt) with the
states and bracketing comparisons in `entrances.json` there,
and the explicit [paired loops](returns.txt). There is no need to
rediscover favorable loops, reproduce a trajectory or trust a timeout.

## Recheck the proof from the repository root

Use Python 3 with the standard library, assertions enabled.

```sh
d=research/2026-12-29-thresholds
python3 -BS "$d/positions.py"
python3 -BS "$d/plateau.py"
python3 -BS "$d/rooted.py"
python3 -BS "$d/middle.py"
```

The last three scripts with `--print` emit `proof.json`,
`rooted.json` and `middle.json` respectively. Each without the flag
compares its output byte for byte with the record. The presentation
of ordered lists uses sorted inputs. No random seed.

## Choosing the guards

Local diagnostics below used `python3 -BS` and the extremal,
representability and graph methods now in `positions.py` and
`plateau.py`. The pilot programs were outside the proof directory.

* Choose 3 inward and 5 outward digits around each 3, with the old
  pair of connectors available. Sweep floors 4.31083, 4.31, 4.30891,
  4.30183 (1.50+.06/6). Inspect the active masks at 4.309959875239206
  (.72+.02/6), ordinary predecessors (.57+.02/4), then the first
  outgoing digit at 4.31083 (.73+.04/5).
* Try to isolate the maximizing arms with no other occurrence of
  any site on the same list. Read loops with 5 and 6 periods at
  4.31083636, 4.3108, 4.31, 4.30995, 4.30891 and 4.301923
  (1.80+.06/9). Trace the extra occurrences for three specific
  peaks (.76+.04/7). For example from 25 with `121311231` the
  highest past can need an earlier occurrence from 33.
  Test entrances with no earlier site at 4.31083636, 4.31, 4.30995,
  4.30891, 4.301923, 4.30183, 4.30 (2.38+.04/7) and compare
  isolated and free inward maxima at 4.30995 (.72+.03/6).
  The stationary tests from here on remove both connectors.
* Split future words with a maximum of 17 added digits at
  4.31, 4.310836359469, 4.310791246015 and 4.30995987524
  (1.34+.04/7). At 4.31 retain 28 bans. Find the lowest
  remaining obstruction with extremal inward reading (.75+.04/7)
  and check each of the five closest lower obstructions has no
  later hit (.72+.03/5). Inspect the earlier 12-edge path into
  25 (.57+.02/4), compare three lists of exclusions (.73+.02/5),
  and remove just the aligned `211312113121` from 33
  (.59+.03/6).
* A trial for a general one-sided test used a reverse reader
  retaining the longest relevant prefix of the future. Compare
  0 to 27 steps of avoidance to indefinite avoidance at
  4.30995, 4.30891, 4.30183, 4.30 (2.24+.10/8, 1.13+.06/6
  at 4.30183). Then use an explicit pruning of dead states.
  For each distance 0 to 46, optimize the actual past over
  earlier readings that beat the extreme with no earlier site
  at each site seen, reversing comparison at odd distance.
  Also run the opposite direction, using the usual forward
  memory. Same four levels (3.23+.11/11), then 4.308, 4.307,
  4.306, 4.305 and 4.302 (2.64+.04/7). For the first two lists
  the inward comparison stops at distance 12. For the lists
  starting at 4.30 and 4.30183, still undecided at 46. Examine
  discrepancies at 4.305, 4.30183 and 4.30 (1.80+.06/6) and
  specific peaks from 8, 18, 25 (1.57+.09/5). A later trace
  at 4.30183 and 4.30 (2.51+.07/6) found the repeat `12131121`
  from 18. Compare its inward value with isolated values
  (1.49+.06/5) and its possible following digits with 4.31
  (.63+.05/4). This motivates a question about long memory,
  and is not a negative certificate.
* Use the 149-site list in the stationary graph, inspect the past
  or the future at 4.31 (1.26+.04/7). Both have the same two
  limiting heights. Verify the 4 bridges at these heights
  (1.08+.04/5). Try lengths 0 to 4 on both sides (1.63+.05/8),
  then use the isolated extreme even to discard entire cylinders
  before the length limit (1.68+.03/7). Regenerate positions
  (1.04+.04/6), the ten finite answers (1.71+.05/9), inspect
  the inclusion witnesses (.01+.01/6) and check again after
  adding the equality tests at the large endpoint (1.63+.03/7).
* The first doubled-root tests encountered dead vertices with
  unfinished obligations (1.16+.06/8 and 1.13+.03/7).
  Delete only sinks and their dead predecessors (2.25+.04/9)
  then check the 49 entrances individually for past tests
  of lengths 4,3,2 (6.60+.07/10). Recover the obligations
  on both bracketing paths (1.67+.04/5).
  `rooted.py --print` 2.23+.09/9.

## Finding an interior example for the restricted comparison

Here “interior” refers only to $b<q<c$. Use `corner` and
matrix updates from [the projective search](../2026-12-29-rational-contacts/graphs.py)
at the reflection $131/100-x$. Begin with $T_{4.30}$ or $T_q$
forbidden everywhere else. Read the two arms from each candidate
bridge toward the outside in order of smaller continuant.
Repeated states include both vertices and the projective matrix
up to sign. Memoization and all size stops below were for **finding**
paths. Treat failed runs as unknown.

* DFS, with number of cached states and depth bounded by (6000,720)
  at each start (1.56+.08/8), then (48000,480) (5.26+2.32/14).
  The stronger list gave loops from ordinary 18 and 31.
  Try retaining distinct rotations in digit order 213 at
  24,000 and 30,000 states respectively (2.34+.07/10 and
  2.50+.04/9). No pair found. Try SCC returns at 31 or more
  precisely from the detector pair (41,52), in ordinary edge
  order at (47000,480) (1.43+.05/6) then (86000,300),
  (93600,840), (120000,480) (3.91+.09/10).
  From (86000,300) save a single cycle after one more inward 3
  (1.93+.06/6). This short initial path gives $M$.
* From $M$ and its dual do two breadth-first traversals in
  opposite directions. Use the side with the smaller accumulated
  continuant, initialized at 1 on each side. At a meeting,
  reverse the second path by transposing digit matrices.
  In the dual representation this gives only positive digit
  labels. At 17,000 and 62,000 visited records per direction
  (1.27+.05/6 and 1.75+.03/6) there are 1 and 28 exact
  meetings. Inspect the seven distinct pairs (1.87+.07/6).
* Also try one last step on either side before matching.
  Missing `Counter` import at 95,000 (2.03+.06/9), then
  95,000 (3.53+.04/9) and 180,000 (6.18+.07/13), producing
  22 and 103 pairs. Check prefix separation and trial powers
  (timings below), then split each pair at all possible
  partial lengths and swap suffixes at equal signed projective
  vertices with matrix entries of modulus at most 500. This
  gives 134 pairs after two rounds including one to check
  stabilization (1.61+.08/6). Try one extra digit when a meeting
  is missed at 182,000 per direction. Combine with the earlier
  list and repeat the splice twice (11.97+.12/19).
  Keep the 187 distinct pairs in sorted order.
  Numerical diagnostics only, including prefix checks, sorting
  and pressure estimates, took 1.12+.04/5, .15+.01/4,
  .02+.01/4 and .02+.01/4.
* Validate direct matrix products and every border (1.33+.06/6).
  Check the unattached extremes (1.05+.05/6 and 1.33+.04/5),
  binary masses through length 8 and first binary digits
  (1.10+.05/4). The first binary extension check incorrectly
  used empty memory at 16 (1.17+.05/6). Repeated twos in
  the detector use vertex 37 (1.12+.04/5), with which the check
  passed (1.32+.03/6). The argument for full local dimension
  invokes [Moreira, Theorem 1](https://arxiv.org/pdf/1611.00933#page=1).
  It needs the strict binary mass test only at length five.
* No individual left or right label of these 187 pairs was
  cyclically equal to its reversal (.02+.01/4). Try reverse
  labels from all 78 vertices and compute their closed sets
  (1.47+.08/6 and 1.17+.03/6). For a connection to the dual
  start, meet one forward path with the dual of another.
  Capped at 17,000 this hit the time limit (4.97+.04/5).
  Cache the usable right states and keep up to the first 501
  hits at 9,000 (1.14+.03/6), giving the pair used here.
  Verify direct and reversed matrices and paths, including
  the reversed connection read in its actual orientation
  (1.16+.05/6, 1.15+.04/6), then all checks (1.17+.03/6).

## Final replay and remaining problem

Checked the links and displays in the five notes, then ran
`positions.py` 1.08+.03/6 and `plateau.py` 1.67+.02/7.
The first `rooted.py` invocation (.56+.02/8) hit an import
error after an unused import was removed upstream in `plateau.py`.
Import the exact fraction class from `positions.py` directly.
`rooted.py` 2.10+.03/8 and `middle.py` 1.16+.02/6.
All four checks complete. In particular the three recorded
outputs matched byte for byte.

A next problem for the central construction is to retain the
49 entry bands with the 28 future exclusions. Some of those
exclusions have only seven consecutive active digits. A proof
for eight active digits cannot simply be reused. Isolated
representations do not give any uniform interval at the midpoint.
No changes to the stored intervals, figures, pinned source or Lean
claims here.
