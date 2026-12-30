# Sources and numerical work

30 December 2026 UTC, base `08bc3a96c0b02f6d45ea7dcf46873288b7b1adad`,
unchanged read-only `upstream` at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The [two-lattice problem](../2026-12-30-two-lattices/README.md)
motivates both the geometry and the prescribed crossings.
For related single-tessellation cutting sequences see
[Dong et al., p. 10](https://math.colgate.edu/~integers/z47/z47.pdf#page=10).
There is no reliance on an external tessellation theorem.
The [construction](cells.md), [height test](height.md) and
[turn restriction](turns.md) are analytic. All checks here are
local. Times below are user + system CPU seconds / resource limit.

## Replay

Use Python 3.12.2 and the following commands in the repository.

```sh
set -e
d=research/2026-12-30-quadrilaterals
(ulimit -t 8; /usr/bin/time -p python3 -BS "$d/small.py")
(ulimit -t 6; /usr/bin/time -p python3 -BS "$d/surd.py")
(ulimit -t 5; /usr/bin/time -p python3 -BS "$d/avoid.py")
```

* `small.py`, .07+.01/8, computes the full cover from the digit
  rules alone. The multiset of lengths 3 through 7 has counts
  44, 129, 59, 12, 2. The code checks the finite part of
  [the product proof](products.md) for the complete phase square.
* `surd.py`, .02+.00/6, checks the alternative proposals in
  `boxes.txt`, SHA-256
  `d9f5c1dde545cf64290e261007d84495331ca3c097b72ec70e5d229e52a776d4`.
  Output `246 1029 4096`. It also checks the elementary split
  comparisons used for the infinite argument.
  Three mutations were rejected (.03+.01/5 including another
  successful check). Repoint the module's `__file__` to a temporary
  directory, call `verify()` with the first line deleted, then with
  the last pair of the first line deleted instead, then with
  the first line replaced by `16 0 0 01/01`. None of these changes
  was made to the actual certificate.
* `avoid.py`, .31+.01/5, six complete strict exclusions at the
  [specified thresholds](obstructions.md). The earlier two-row
  run using 4.545 and 4.1 at $d=.5,.7$ completed in .05+.01/5
  with 969 and 1,289 nodes.

## Exploration of prescribed sides

The remaining program names are local discovery files in
`work/quadrilaterals`. A missing certificate in any of these
trials gives no inference of existence or nonexistence.

Let $P=1/d^2$. Necessarily $x,P/x,y,P/y$ lie between the roots of
$X^2-TX+P$. For each signed phase $\theta$, start with this interval
and cut out neighborhoods of $a=p/q+\theta$ for small $q$.
`probe.py` uses $(p,q)=1$, the roots $l,b$ and the two offsets
$1/(q^2T+1/(a+l))$ to the left and $1/(q^2T-1/(a+b))$ to the right.
Intersect the surviving intervals with reciprocals in the opposite
phase scaled by $P$, and test the two extreme sums for the two signs.
`reach.py` uses instead
$$
   (P/(P/a+T/2-\sqrt{T^2/4-P/(qa)^2}),
             a+T/2-\sqrt{T^2/4-1/q^2})
$$
for a positive site $a$, with lower end zero in case of a negative
radicand. `posit.py` explicitly skips nonpositive $a$ after an
exception in the wider determinant test. The ordinate $T$ and
the coefficients in these probes are all doubles.

The command pattern in the local directory was `python3 -BS probe.py`
or `python3 -BS` with `from posit import offsets`, for example,
followed by `offsets(d,T,N,H)`. Here $N$ is the maximum denominator
and $H$ uses phases $i/H,j/H$, $0\le i\le H/2$, $i\le j<H-i$.

* `probe` at $d=.5,N=5,H=100$ and $T=4.1,4.15,4.2,4.3,4.4,4.5,4.6,4.75,5$
  found respectively 418, 165, 138, 91, 65, 2, 0, 0, 0 candidate
  obstructions (.32+.01/6). At $N=15,H=200,T=4.5,4.52,4.55,4.6,4.65$
  the counts were 28, 8, 0, 0, 0 (3.28+.01/12).
* `reach` at $d=.5,H=200,N=8,T=4.52,4.58,4.62,4.66,4.71,4.8$
  found 9 at the first value, none later (.01+.01 to generate,
  1.84+.01/9 to run). At $N=14$ and $T=4.53,.01$ steps through
  4.56 it gave 8, 1, 0, 0 (2.30+.02/11). The survivor at 4.54
  was $(49,49)$. Nine-step bisections on $[4.2,4.66]$ for
  $N=8,20,35$ and the thousandths
  $i=250,245,240,238,241,243,244,246,247,248,252,255,205,200,195$
  with $j=i$ except $j=483-i$ for $i<210$ gave a best observed
  lower trial of 4.545 (3.22+.01/8). For phase .245 and $N=30$
  the candidate rectangles numbered 2, 6, 24, 64 for
  $T=4.546,4.55,4.56,4.6$ (.37+.01/4).
* A sweep at $H=60,N=7$, $T=4.1$ and if nonempty at 4.31,
  through $d=.5,.51,.52,.54,.55,.56,.5774,.59,.62,.65,.69,.708$
  then stopped on division by zero at .8 (.59+.02/10).
  With `posit` at $T=4.1,H=72,N=6$ take
  $d=.508,.51,.515,.54,.575,.58,.6,.63,.67,.69,.70,.71,.73,.78,.80,.85,.90,.95,.99,1,1.01,1.05,1.1,1.15$
  (.62+.01/11). At $H=125,N=10$ take
  $.67,.68,.69,.70,.71,.72,.73,.74,.75,.78,.80,.90,1$
  (2.34+.01/10). The latter found two candidate pairs at .70.
* With `posit` at $T=4.583,N=9,H=120$, take
  $d=.5,.501,.5025,.505,.5075,.51,.5125,.515,.52,.525,.53,.535$
  (1.93+.03/10). The positive counts from .51 through .53
  were 2, 8, 19, 15, 16, 1. No obstruction seen for $T=4.66$,
  $N=8,H=96$ at $.505,.5075,.51,.5125,.515,.52,.525,.53,.535,
  .54,.55,.555,.56,.565,.57,.575,.58,.59,.60$ (1.78+.00/12).
* `boxes.py` checked the two-dimensional square more directly
  in doubles. At $N=11$ the 4.53 trial retained test points
  for symmetric phases .25, .245, .24, .243 and .247 (.06+.01/9).
  At $N=25$ the pairs $(.245,.245),(.2,.28),(.235,.24),(.195,.29)$
  suggested obstructions at 4.53 but retained test points
  at 4.55 (.73+.01/11).
* `avoid.check` at $d=.5,.7$ with the final phases used initial
  bounds 4.545, 4.1 and tried increments .1, .05, .02, .01,
  .005, .002, .001, .0005, .0002, .0001, .00005, .00002, .00001
  (.81+.01/8). Also tried $d=k/1000$ for odd $k=709,\ldots,757$
  at 4.1 with symmetric phases $(205-3(k-709)+4i)/1000$,
  $0\le i\le10$ stopping at first success per $k$ (1.44+.01/11).
  Then try the exact script's rows, plus
  $(21/40,1/3),(13/25,8/25),(5/7,2/9),(32/45,3/13),(5/7,5/22)$
  in $(d,\theta)$ coordinates, cap 6,000 nodes, starting with
  4 and adding whenever certified the following ten-thousandths
  5000, 2500, 1250, 625, 312, 156, 78, 39, 20, 10, 5, 2, 1
  (1.31+.01 and 1.46+.01/10 per run). Only the selected
  fully checked certificates are used. This did not compute
  the exact optimum on any individual side.

## Four-digit products

Use the same local directory. `python3 -BS hall.py` tested
a sampled product cover with both coordinates between .535
and 2.7, prefix depths 0 through 3 and phase mesh denominators
20, 30, 30, 20. Worst observed lower ends of the component
containing 4 were about 2.27, 1.38, .884 then a time limit
(4.94+.07/5). `cover.py` on closed bins used depths 1 and 2,
denominators 32 and 24, lower product goals 1.5 and 1 and no
tilt of .535, with 4 and 26 failures respectively (.14+.01,
1.65+.00/4).

The C++ trials used GCC 14.2, `../escape/cxx -std=c++17 -O3`
and the macOS SDK 13.3 wrapper, with the usual library version
warning. For numeric proposals use the same integer shifts, digit
words, gap and hull ratios as [the exact proof](products.md),
with strict comparison margins $10^{-10}$ and adaptive bisection.
Typical command

```sh
env TOP=4 ./filled 2 10 .535 4 .75 1 0 export > tiling
```

Arguments are maximum prefix length, maximum bin depth, initial
lower factor cutoff, upper factor cutoff, starting product, tilt
or first-digit cutoff, rule and optional output flag. In `digit`
and later programs the lower factor cutoff is replaced by positivity.
A failure count of 24 or more stopped that run.

* `try` with depth 2, bin depth 10, factor cutoffs .535 and
  2.7, lower product 1, rule 0 without tilt gave 593 nodes
  and 1,400 proposals. Lower product .75 and rule 2 (add .1
  to the lower cutoff for phases below half and subtract
  above) stopped. Compilation .65+.34, runs below .02 each,
  cap 12. `high` also imposed the lower product bound
  $1-\theta(1-\theta)$ per phase. First compiler path was
  wrong, then .54+.11/10 to build. Rule 2 with shifts 0,
  .02, .05, .1 failed in all cases, below .02 per run.
* `digit` uses the complementary digit limits in (9), initially
  omitting the upper limit 2 on $k$. With upper cutoff 2.7
  and lower product .75, taking 1, 2 or 3 for the allowed
  first digit at $k=0$ in the upper half gave two successes
  and one stop (.01+.01 generator, .60+.14 compiler, below .02
  each, cap 12). With 1, tests decreasing the product floor
  to .55, .45, .35, .25, .2 all stopped (cap 4).
  `longer` accepts `TOP` and gave success with upper cutoff
  2.707, bin depth 11 and product ends 4, 4.1, 4.2, 4.25,
  4.3, 4.4, 4.5, 4.6 then stopped at 5 (.55+.11 compiler,
  below .03 per test, cap 5).
* `filled` imposes $k\le2$. For ends 4.6, 5, 5.12, 5.2,
  5.35, 5.4, 5.42 the numeric checks all passed (.54+.10
  compiler and below .02 per test, cap 7). Use the analytic
  proof for the upper range instead. The export command above
  (below .01/6) used source SHA-256
  `6303e9a76c61c2e2e1083c20fa43de7c7a9cefcf405cd426db0994debcb28aa9`.
  At prefix depths 0 and 1 this proposal search stopped
  without completion (below .01/4). The output uses zero-based
  indices with the prefix in preorder, then the four possible
  integer shifts, then the three split indices. An initial
  converter used the opposite order of prefix and shift
  (.01+.01/6). The exact checker rejected the result on
  a $k$ condition (.01+.01/6). Re-encoding in the specified
  order (.01+.00/6) gave the checked `boxes.txt` above.

The next question is how to **choose** the crossed sides at
height 4.1 while satisfying both inequalities on every crossing.
The four-digit threshold does not supply those inequalities at
the lower height.
