# Direct pullback of excluded chambers

28 December 2026 UTC. Base `0b173fbd5e2230812c1979d9b09335004c1eab74`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Floating-point diagnostic only. Local names refer to
`work/chamber-pullback` (`b`), `work/hinge` (`h`) and
`work/escape/cxx` (GCC 14.2). Inputs `one1`, `low1`, `mid1` are the
[earlier models](../2026-12-28-projective/experiments.md), respectively
excluding `131`, excluding `131,2132,2312,2313,3132` and excluding
`1313,3131,21312`.

Use the [bilinear charts](../2026-12-28-projective/cover.md). At
each configuration split the arm with larger linear coefficient.
For each one-digit child the parent coefficients must pull back
to an exterior piece or to a previously excluded piece in the
child chart. Intersect these unions over the possible digits,
with both orders allowed at the child. Store the result as
polyhedra indexed by a bounding volume hierarchy. Use
$Q/(P+Q)\in[.022,.5]$, curvature factor 1.023, 64 samples in
the volume diagnostic. Changes of order, points leaving the
chosen domain, degeneracies and numerical tolerances are **not**
verified. In particular loss of possible child exclusions on
leaving the domain can give an artificially small excluded region.

## Commands and limits

Use `make.py` to adapt `center.cpp` with `VM=60` and
`skiperr=2.e-11`. Restore `b0` and `r1` as `boxes.hpp` and
`run.hpp` for the first run, then use `trim.py`, `anch.py`,
`profile.py`, `strahler.py` for successive variants. Build each by
`work/escape/cxx -std=c++20 -O3 "$b/first.cpp" -o "$b/$exe"`.
Two initial compile errors concerned a missing `full_depth` and
constructor for the anchor test and were corrected. Completed
builds took 1.68, 1.72, 2.14, 1.82 and 1.83 CPU seconds under
limits 28, 19, 30, 25 and 25. Runs below were bounded scratch tests.

```sh
CAP=11000 "$b/first" "$h/one1.in" 14
QMIN=.18 CAP=12000 "$b/first" "$h/one1.in" 14
for z in .02 .06 .12 .18; do
  ZPAD=$z CAP=4600 "$b/btrim" "$h/one1.in" 21
done
# (k,hz) = (2,0), (3,0), (3,30), (4,50)
CAP=2200 DEEP=$k HZ=$hz "$b/a1" "$h/one1.in" 22
CAP=27000 TOTAL=351000 "$b/tree" "$h/one1.in" 13
CAP=14000 TOTAL=238000 "$b/tree" "$h/low1.in" 10
# (input,n) = (one1,13), (low1,9), (mid1,11)
CAP=26000 TOTAL=340000 "$b/rank" "$h/$input.in" "$n"
```

* The first run reached 152,491 pieces at round 12 and hit the
  row limit at 13. The .18 trial finished with only 35, affected by
  the domain issue above. CPU 0.96 and 0.02 seconds, limit 28.
  Height padding in `btrim` hit row limits at 11, 9, 8 and 8
  (0.48, 0.24, 0.21, 0.30 s).
* `a1` retained old exclusions and subtracted them from new ones.
  For each fragment use enclosing halfspaces from pairs of
  depth-$k$ hull endpoints (or diameter .0007) and angle bounds,
  optionally rounded to multiples of $1/\mathrm{HZ}$. Limits
  at 9, 10, 10, 11 (0.48, 0.34, 0.29, 0.62 s).
* `tree` reached 304,348 pieces at round 13, 151,857 new.
  Of those, 128,559 had one child, 19,658 two, 3,640 three.
  The largest terminal count was 19. The `low1` run hit the
  total limit at row 114 in round 10. CPU 1.66 and 1.23 s.
* `rank` assigned zero at exterior leaves and increased the
  maximum child rank by one if shared by at least two children.
  Maximum ranks were 3, 2, 2. Counts by rank for new pieces in
  the final `one1` round were 8,584, 105,276, 37,924, 73.
  CPU 1.64, 0.66 and 0.63 s under 25 s limits.

No recurrence or general rank bound follows. The next issue is how
to control simultaneous branching without enumerating entire
exclusion histories. The [finite cut test](../2026-12-28-boundary-fibers/README.md)
addresses a related question in the three-word case using a
previously verified strict table.
