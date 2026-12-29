# Terminal searches on the two backgrounds near 4.30

29 December 2026 UTC. Base `0b625fc60ad8a61f70b95212ee6b1506af59470f`.
Same pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
These are small floating point search diagnostics. **INCOMPLETE**.
There is no new certified row or interval. Neither exhaustion of an
iteration budget nor loss of a candidate implies nonexistence.

Compare the [previous sampled search](../2026-12-28-projective/experiments.md),
[faces](../2026-12-28-facets/README.md),
[rectangles](../2026-12-28-rectangles/README.md) and
[pullbacks](../2026-12-28-chamber-pullback/README.md).
The models are drawn from the [width pilots](../2026-12-20-width/pilots.md).
Use the suffix automaton of memory at least one with the five bans
`1313 3131 21312 111312 213111`. Add the displayed words and their
reversals. No partial states.

|run|extra|states|
|--|--|--:|
|wave|`13121`|16|
|sweep|`2113121`|23|
|ash|`2113121 131213`|27|

The first two models have nominal ceilings near 4.29985 and 4.30192.
Only the input chart was built for ash. Logs below use local disposable
C++20 and Python 3.12.2 prototypes, not a replay kit.

## Initial tables

```sh
h=work/hinge
b=work/terminal
PYTHONPATH=$h python3 -BS "$b/charts.py"
for p in wave sweep; do
  MODE=2 AXIS=6 "$h/stack" "$b/${p}1.in" 29 1.82 164 7 146 .74 "$b/b$p"
done
AXIS=6 TRIAL=0 BULK=1 WORK=2400 CAP=1500 "$h/inflate" "$b/wave1.in" 29 1.82 164 7 7 .74 "$b/cwave" "$b/bwave"
MODE=2 AXIS=6 "$h/stack" "$b/wave1.in" 53 1.81 344 7 165 .77 "$b/bw53"
```

Chart generation and the two samples cost .05, 7.36 and 7.49 CPU
seconds, capped at 35. The coarse angle samples stabilized after
132 and 89 rounds with scores .893871 and .903265. Checking full
pieces still led to 103,959 erasures on round 7 with one unknown
(13.43 s, limit 25). The finer seed finished at .911647 (22.8 s,
limit 48).

## What happened after seven digits

`near` extends the floating point polyhedron test on a missed centroid,
splitting the side with larger derivative at the center through the
given total depth with a breadth first search of at most 1,000
parents. Clip with the lifted action. `retry` used 68 vertices and
tolerance $2\cdot10^{-13}$. `simple` used 56 vertices, a strict
sign rule and a rescaling cutoff. `scope` intersected child slabs
directly, alongside the masks. It tried to localize a failure
between the nearest hull endpoints. When the hull test did not
settle it, estimate a cut from the deepest surviving hulls, on a
slope grid of 1/48 with shift .12/164, then height grid
$1/(16\cdot164)$. Keep two strips at slope differences above .04.
These operations need enclosures and an independent proof before
use for any positive claim.

Use `generate.py retry.py simple.py barbuild.py track.py merge.py`
in that order with `python3 -BS`, and build each corresponding local
variant by `work/escape/cxx -std=c++20 -O3` (GCC 14.2). Build CPU
times in seconds and caps were 1.76/23, 1.73/60, 1.80/19, 1.88/21,
2.27/27 and 2.37/38.

```sh
AXIS=6 BULK=1 TRIAL=1 WORK=$k CAP=$c BY=$stride RESCUE=$n \
 "$b/$exe" "$b/${p}1.in" 29 1.82 164 7 "$rounds" .74 "$b/test" "$b/b$p"
```

|variant|model|stride|n|k/c|rounds|CPU/cap in s|result|
|--|--|--:|--:|--|--:|--|--|
|near|wave|19|22|3000/1200|1|.18/23|sample|
|near, `DETAIL=1`|wave, sweep|9|28|24000/2400|1|.41, .49/20|samples|
|retry, `TRIAL=0`|wave|1|23|6000/1200|8|60/60|exit 152 after round 7, 2,526 unknown|
|simple|wave|9|28|24000/2400|1|.86/19|609 erasures, 22 unknown|
|simple, finer seed|wave|13|13,17,22|2400/1400|1|.27, .43, .95/48|1,545, 1,358, 1,180 erasures and 1, 3, 24 unknown|
|scope|wave|9|13|5300/1300|6|.44/21|no added cuts on round 4 in the sample, one unknown|
|scope|wave|1|13|5100/1300|12|72/72|exit 152 after round 8|

The finer seed uses `53 1.81 344 7 1 .77` and `bw53`. On the full
coarse wave run the successive new cut counts were 15,263, 16,927,
22,004, 30,589, 33,001, 29,671, 25,672, 22,275. Unknown counts
went from 8 to 43. The 582 initial cases with no surviving hull
had fallen to zero in the last round.

## Returning only to affected moves

Last three variants use stride 1, `TRIAL=1`, `CAP=1300`, one initial
round and .70 in place of .74. Track the source and child boxes
of moves in use and search only inverse images of further cuts
meeting those boxes, keeping the lift indices and doubling the
resolution in the height and mixed coefficient.

* `track` with wave, $n=13$, $k=5100$ collected 1,447,916 records
  initially. The first propagation processed 75,073, then the
  5,100,000 limit was hit at pass 6 (19.40/27 s). The process returned
  0 on this early exit. Its first deduplication used only child
  boxes and could lose parts of a source.
* `merge` included both source and child box hulls. Wave, $n=13$,
  $k=3100$, `MERGE=2 HISTORY=320 UNKNOWNS=3300` used 586,302 initial
  records. At pass 7 it added 25,289 cuts with 605 unknown before
  the CPU limit (exit 152, 38 s).
* Sweep, `merge` with $n=11$, $k=3600$,
  `MERGE=2 HISTORY=144 MINWIDTH=3 CLIP=7 STEPS=8 UNKNOWNS=2200`
  used 758,584 records and added 30,731 cuts at pass 8 with
  372 unknown (23.71/52 s).

The open question is whether the propagation is needed across
all of a nominal parent cell. One alternative is to repair only
the heights of actual long forbidden factors, using the positions
of the intermediate chart visits to rule out spurious failures.
