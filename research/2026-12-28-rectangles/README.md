# Rectangles of adjacent bands and sloping cuts

28 December 2026 UTC. Base `6ec17df16cbd47f31d03876b57eb8e7120d3ce72`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
This is a record of **numerical exploration only**. All short executable
and data names below are local to `work/hinge` (`h`) or
`work/rectangles` (`b`). The four-state input `one1.in` excludes
`131`. Use the [projective coordinates](../2026-12-28-projective/cover.md)
and the [previous search conventions](../2026-12-28-projective/experiments.md).
We want a recurrent family substantially below the verified ceiling.

## Seeds and clipping

```sh
h=work/hinge
b=work/rectangles
MODE=2 "$h/cone" "$h/one1.in" 40 1.83 640 8 270 .62 "$b/ro"
cp "$h/skd" "$b/rs"
python3 -BS "$b/make.py"
"$CXX" -std=c++17 -O3 "$b/bundle.cpp" -o "$b/bundle"
```

The `ro` **sample** mask stabilized at iteration 110 with 17,005 bands,
fraction 0.909139 (CPU seconds 10.29 + 0.03, limit 72).
The `rs` seed uses the earlier three subdivisions of the mixed
coefficient. `make.py` modifies the local `center.cpp` by inserting
`rect.hpp`. Test proposals on a fragment's vertex average in increasing
ranges of total length. For a proposal also try blocks of neighboring
ratio bins and mixed-coefficient subdivisions with a common height
interval about the hit. Prefer fewer clipping planes and smaller
fractional overshoots across the vertices. All runs use GCC 14.2,
double precision and `FIRST=2 CHUNK=2`. Clipping is heuristic.
A cap hit means unknown. Compilation took 1.40 + 0.27 CPU seconds
(limit 21).

```sh
FIRST=2 CHUNK=2 TRIAL=0 WORK="$work" SPLIT="$split" BY="$by" \
  "$b/bundle" "$h/one1.in" "$W" "$width" "$D" "$depth" "$rounds" "$floor" \
  "$b/$name" "$b/$seed"
```

|Name, seed|W, width, D|Depth, rounds, floor|Work, split, stride|CPU used / limit in seconds|
|---|---|---|---|---|
|row0, ro|40 1.83 640|9 1 .5|9000 1 11|.07 / 35|
|row1, ro|40 1.83 640|9 90 .57|9200 1 1|47.26 / 88|
|row2, rs|72 1.88 1920|11 7 .81|6800 3 1|99.05 / 99|
|row4, ro4|160 1.83 2560|10 8 .86|4700 4 1|102.06 / 102|

* `row0` flagged 109 of 117 sampled rows. In `row1` the sixth round
  removed 163,398 of 522,414 live units with 193 capped rows, crossing
  the stopping fraction.
* `row2` completed four rounds with 100,874, 126,950, 144,839 and
  164,681 new erasures. One row hit the work cap in the last of these.
  `row4` completed five, with 87,682, 130,506, 177,179, 229,212 and
  281,671 new erasures. Both hit the CPU limit (exit 152).
* Single-round `TRIAL=1 AXIS=8` tests (limit 55) on `ro` with
  `BY=23 WORK=21000` and depths 9, 11, 13 lost 361, 327, 313 of
  32,392 units. On `rs` with `BY=109 WORK=14000 SPLIT=3` and depths
  11, 13 they lost 515, 496 of 112,476. Other arguments use the
  corresponding seed size above, one round, floor .65. CPU seconds
  including system time were .04, .05, .06, .08, .09.
* `scale.py ro ro$f $f $f $f` duplicates masks in all three directions
  by factors $f=2,4,6$. On these `ro$f` data with `TRIAL=1`,
  `SPLIT=f`, `BY=5f²+1`, `WORK=12000`, $W=40f,D=640f$, width 1.83,
  depth 11, one round and floor .65 the losses were 746/284090,
  615/588728 and 439/888510. CPU seconds .04, .04, .07 for scaling,
  .10, .10, .12 for testing (limit 28). The sampled rows differ.

## Missed centers

`probe.py` inserts the wider-side hull test from `scope.cpp`. For
`steps`, `steps.hpp` adds breadth-first continuation to the seed
bands at the missed point (3,000 nodes, total length at most 30).
Build CPU seconds 2.42 and 1.83, limits 15 and 20. In the above
command use `TRIAL=1 SHOW=11000 LEVEL=30`, seed `ro`, one round,
floor .5, and the indicated executable instead of `bundle`.

|Run, executable|Depth, axis cap, stride, work|Misses|Hull survives to 30|First hit lengths|CPU / limit|
|---|---|---:|---:|---|---|
|probe1, probe|11 8 3 12000|2468|2116|unmeasured|.25 / 21|
|pr2, steps|11 8 3 12000|2468|2116|12–27|.23 / 21|
|pr3, steps|16 10 7 11000|1051|731|17–29|.25 / 35|

The two hit counts were 2116 and 731. These are point tests.
They do not justify covering the parent fragments.

## Sloping strips

`bend.py` adds `edge.hpp,curves.hpp,bendmain.hpp`. At a missed
point take the deepest surviving child hulls (break ties by smaller
weighted total width). Approximate the difference of their centers
by $r$ in twelfths. With central ratio $q_c$, the new section uses
$L=t-q_c r,H=t+(1-q_c)r$ and $Z=(1-q)L+qH+GLH$.
Delete the strip of width $1/D$ in this parameter. For each child
strip choose one side to cover in the preimage. `bend` checks existing
parent deletions lazily after a miss, `sweep.hpp` in `sweep` applies
them at the start. Build times 1.42 and 1.61 CPU seconds (limits 22,16).

Use the `row1` template with `SLP=12`, depth 9 and the following changes.
Fractions are sampled on the seed rows that were actually visited.

|Run, executable|Rounds, floor, work, stride|CPU / limit|Observation|
|---|---|---|---|
|curve1, bend|8 .75 3800 5|2.02 / 37|round 4 added nothing, 5 unknown, .983730|
|curve2, bend with `HIGH=0` (horizontal)|8 .75 3800 5|1.92 / 37|round 4 added nothing, 4 unknown, .972833|
|curve3, bend|5 .7 4000 1|56.03 / 56|CPU stop 152, 134, 674, 927, 974 unknown in four rounds|
|s1, sweep|5 .7 4000 1|53.24 / 55|finished, 0, 8, 78, 261, 532 unknown, .803127|

None of these trials shows closure or an obstruction to it.
Can one retain the facets bounding a true gap instead of cutting
all the way across a row, while keeping the number of fragments
small enough for an exact replay?
