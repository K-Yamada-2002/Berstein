# Parameters and replay

2026-12-29 UTC. Source `f8c40add2be13f2768797e990e096558b952f154`,
fixed read-only upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Local, one process per check, no external input files. In particular
only standard-library Python and the existing
[graph builder](../2026-12-20-levels/levels.py) with
[its data](../2026-12-20-width/maxima.json) are used.
The analytic arguments additionally use the transfer estimate
cited in [scales.md](scales.md), the
[local slice lemma](../2026-12-28-chambers/local.md) and
[the Hecke estimate](density.md#counting-the-rational-matrices).
No finite computation is used as evidence for those theorems.

```sh
set -eo pipefail
rco=research/2026-12-29-rational-contacts
(ulimit -t 6; time python3 -BS "$rco/algebra.py")
(ulimit -t 18; time python3 -BS "$rco/graphs.py" 14 10 35000 | diff -u "$rco/ordinary.jsonl" -)
(ulimit -t 18; time python3 -BS "$rco/loops.py")
(ulimit -t 8; time python3 -BS "$rco/relative.py")
```

On this machine process CPU seconds (user + system) were
.56+.03, 5.14+.03, 5.31+.02 and .84+.04. Limits above are in
CPU seconds and can be increased on slower machines.
All completed, no `UNKNOWN` and exact comparison with
[the single-cycle report](ordinary.jsonl) and [the double-cycle
and control report](loops.json). The last check uses its own
assertions. Use `loops.py --dump` to regenerate the second report.
No proof checker or registry changes.

* [Algebra](algebra.py) checks 5,456 binary words with two 2s
  added at each end. Interior lengths 4,6,8,10,12 gave
  14,52,195,775,3066 distinct denominators with peak multiplicities
  2,2,4,3,4. For instance `22211222` and `22221122` both
  give $m=1045$. Both orientations, exact identities, graph
  legality and 21,824 signed coordinate changes passed.
* [Ordinary search](graphs.py) used radius $1/10$,
  $1\le m\le14$, at most 35,000 states per search, only at
  the all-2 vertices. X had 689,887 states across the samples,
  peak 2,910, longest entrance 1,509 and cycle 1,612 in
  single-arm steps. For cp35 the counts were 686,496, 2,767,
  1,852 and 1,166.
* [Branch search](loops.py) uses a cap of 20,000 states per
  sample in the ten-state graph. Total 1,302,445, peak 3,890,
  entrance 2,284 and cycle 2,262. Hashes record both branches
  and the entrance in enumeration order, with signed digits
  offset by 4 and byte 4 as terminator. The two exact returns
  are checked before hashing. Across the 1,137 pairs of
  returns the largest contraction cost in bits on a separating
  arm was 2,437. Six ordinary negative controls took at most
  8 states each.
* [Relative products](relative.py) checks the integer reductions
  in (9) on all 217,857 ordered pairs of like order. Here the
  row lattice has at most one representative in the box since
  two differ on the left by an integer matrix within $1/2$ of
  identity. The three last columns count pairs at radii
  $m^{-2/3},m^{-1},m^{-4/3}$ respectively. For instance at
  $m=14$ they give 90,560, 22,740 and 2,684. The proof of (9)
  allows a constant factor for the representative count in
  larger compact sets.

## Preliminary runs

Times are again CPU seconds, with the limit after the slash.
Exploration was superseded by the checks above.

* Binary product enumeration of even lengths 2 through 12,
  stopping at the first $b-c=2$ (.02+.01/4), selected `1112`,
  already present in [the multiplier construction](../2026-12-29-transpose/multipliers.md).
  A direct multiplicity count for the parameters of `algebra.py`
  gave the same five class counts (.08+.04/2).
* Graph sanity checks .05+.03/4. `graphs.py 8 10 15000`
  .18+.03/8 and `graphs.py 14 10 35000` 4.73+.02/15
  before enabling the second-cycle mode. The call `search(m,k,3000)`
  for $m=1,\ldots,6$, $k=5,4,3$ (radius $1/k$) returned both
  hits and misses and no unknowns, 1.36+.03/5. The controls
  were then extracted and replayed, .05+.02/2.
* Comparing X with cp35 (.04+.03/2) did not give the needed
  containment by simple factor bans. Testing the five shorter
  bans (.04+.02/3) did. A disposable version of the branch
  search on that graph with the same 20,000 cap gave all
  pairs, 6.66+.14/13. `loops.py --dump` took 5.55+.07/18.

The next question is whether for one **fixed** small positive
radius the rejection probabilities tend to zero along some
unbounded sequence of $m$. All reported positive samples are
finite. There is no interval claim.
