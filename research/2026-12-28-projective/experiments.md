# Discovery record

2026-12-28 JST. Initial local trials started with Berstein
`4950135c61b6b62958d1a8fe95307424fa1715a6` and continued on
`059863d02e615e295385b358ceddd7451b84454d`. The iterated construction
was completed on `5f883aa40041deca0ecd1e7705c14dd9cc1e766b`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` stayed read-only.
The [width chart generator](../2026-12-20-width/chart.py) supplied
initial estimates. The exact proof uses only the local files.

### Search procedure

Local disposable programs in `work/hinge`, single process, GCC 14.2
C++20 at -O3 and Python 3.12.2. A chart starts with the suffix
automaton, its past-shape bounds and forward hulls. Map its lower
and upper endpoints to $-1/2,1/2$ by a linear fractional map with
denominator $1+rz$, using the midpoint $r$ of the past-shape interval.
Round matrix entries to multiples of $2^{-32}$. For the exploratory
mixed bound, with forward endpoints $m,M$ and past-shape endpoint
$v$, take $d=(v-r)(M-m)/((1+vm)(1+rM))$ and round 1.01 times the
larger $|2d/(2+d)|$ to the same lattice. The angle cuts approximate
$1/(1+\exp(Aj/W))$ for $j=W,\ldots,0$. These choices only propose
the exact integers in [ordinary.json](ordinary.json).

For each label pair, sign and angle bin, store a bit mask on a grid
of $D$ height intervals. Start with all interior bands. Pull back
allowed child bands under legal pairs of total length through a cap.
First discard strips missed at selected sample angles and mixed
coefficients, iterating to a stationary or stopped mask. The second
stage clips actual three-dimensional pieces in floating point, first
using short moves, then finding moves for the centroid of an uncovered
piece and clipping by them. A miss can delete a height strip. Bounded
work and fragment limits in discovery can discard more. Record useful
moves. Rebuild *all* coverage on the rounded input with integer
operations. Only the two verified replays establish recurrence.

### Bounded trials

In the following notes $W,A,D$ denote the half-count of angle bins,
logarithmic span and height resolution, and $d$ the total move length
limit. Scores are fractions of grid mass in the trial masks, with
different grids not directly comparable. Stationary samples do not
mean whole-cell coverage. Stops, missed samples and resource limits
are inconclusive about the actual sumsets.

* `one` forbids `131`. `four` forbids `1312,2131,1313,3131`. `mid`
  uses the three final bans. `low` uses
  `131,2132,2312,2313,3132`. Suffix 1 or 2 on file stems specifies
  minimum label memory. Initial charts used
  `python3 -BS work/hinge/chartin.py one four low`.
* `pilot one2.in 82 2.0 192 6 400 1 .48 final1` stabilized in
  round 192 at .907934 over 13,284 rows by eight-corner sampling.
  In `measure` every fifth row gave 815 of 2,657 with a missing
  intermediate sample. `range` with 27 probes and $D=3072$ stopped
  at round 320, 24 changes, CPU 54 s. `count` with five subdivisions
  per dimension missed 42,313 of 151,000. `block` with $S=2,T=4$
  and cap 32 fell from .852 to .798 in 120 CPU s.
* `solid` on `one2`, 160, 2.3, 640, 7 reached .88614 in round 107
  (65 CPU s). `cycle` with $S=8,T=24,d=8$, cap 400, twice the
  resolution went from .871531 to .848222 (174 s). `first` with
  eight terminal boxes and $d=7$ stopped at .83754 in round 14
  (36 s). The endpoint slope trial `anchor/reach.cpp` with
  $W=64,A=1.8,d=6$, padding .00022, trim .001, minimum .0003,
  slack .000005 stopped at .927728 in round 86 (46 s).
* `ribbon` on `one1` with first-digit extreme hulls at 52, 1.8,
  320, 6 stabilized on corners at round 81 with 1,664 rows and
  41,897 bands. Halton 257 reached .8381 then stopped. At 56, 1.95,
  768, 7 it was .9207 in round 288, unfinished. `pivot` on 56, 1.95,
  320, 6 with 4 coordinate choices stabilized on corners at .879661
  in round 183, versus .697927 at 224 without them. With 27 probes
  it stopped at .719639 in round 121. `fold` fixed one shape at
  midpoint and padded the other by .025. At 48, 1.8, 256, 6 and
  OVER 14 four corners stabilized at .878737 in round 59, nine
  samples stopped at .761575 in round 30.
* `cone` on `one1` at 80, 1.9, 832, 7 with MODE 2 stabilized on
  probes at .911444 in round 109. At depth 8, MODE 4, it reached
  .874839 in round 125. `stack` phased through depth 11 was .893192
  at 176. `MODE=4 SPLIT=3 stack one1.in 72 1.88 1920 11 350 .884 skd`
  stabilized on a 5 by 5 angular sample after 328 rounds at .927861,
  6,912 rows and 159,940 runs. Broadening samples by $1/512$ in
  `tile` changed 1,563 of 8,250, broadening by $10^{-6}$ changed two.
* On this seed, `CAP=9000 BY=173 DETAIL=2 SPLIT=3 poly one1.in 72 1.88 1920 11 1 .7 tmp skd`
  gave 33 misses and 5 limits. The centroid strategy `center` with
  WORK 20000, BULK 1, CAP 2000, BY 173 gave 38 misses and 271
  deletions. At TRIAL 0, WORK 3800, BULK 1, CAP 900, SPLIT 3,
  28 requested rounds, six finished in 125 CPU s. Deletions grew
  from 100,794 to 129,826 with 1,593 limits. `scope` with DISPLAY
  1500, BY 17, WORK 8000, BULK 1, CAP 2000, SPLIT 3 found 3,449
  of 3,563 missed configurations still had a candidate by depth 36.
* `fiber` on `one1` at 56, 1.86, 640, 8 with RX 3, RY 2, TRIAL 0,
  WORK 3600, BULK 1 and CAP 1100 started from MODE 2, stable in
  114 rounds at .908613. It stopped in round 13 at .82457 with
  534 caps, CPU 65 s. TRIAL 1, WORK 60000 and CAP 4000 gave
  54,457 erasures. `four1` with 37, 1.72, 392, 8 MODE 3 gave
  .918407 at 145. Clipping reached .55 with 1,041 caps in
  round 10 and stopped at CPU 65 s.
* `mid1` at 17, 1.4, 64, 6 MODE 3 stabilized after 113 rounds
  and then six centroid rounds. PAD .0005 gave floating coverage.
  18, .75, 36, 6 stopped at .688241 in round 55. In the floating
  enlargement trial, (14,1.35,36,5), (10,1.63,44,6),
  (8,1.56,44,6), (7,1.54,56,6), (6,1.63,64,7) lost their masks.
  (8,1.65,64,7) stabilized. The final choice is below.

### Selected data

The historical discovery commands were as follows, with paths
relative to the repository root. Working binaries, proposals and
checkpoints are disposable. Use the [replay](README.md#reproduction)
for an independent run without discovery artifacts.

```sh
h=work/hinge
r=research/2026-12-28-projective
PYTHONPATH="$h" python3 -BS -c "from chartin import *;generate('mid',1)"
MODE=2 "$h/stack" "$h/mid1.in" 12 1.52 36 6 145 .74 "$h/basem12n36"
PAD=.00003 TRIAL=0 WORK=4200 BULK=1 CAP=1400 "$h/inflate" "$h/mid1.in" 12 1.52 36 6 17 .8 "$h/m12n36" "$h/basem12n36"
PAD=.00002 TRIAL=1 WORK=4200 BULK=1 CAP=1400 "$h/hint" "$h/mid1.in" 12 1.52 36 6 1 .8 "$h/m12hints" "$h/m12n36"
python3 -BS "$h/define.py"
PYTHONPATH="$r" python3 -BS "$h/route.py"
PYTHONPATH="$r" python3 -BS "$h/range3.py" 48
PYTHONPATH="$r" python3 -BS "$h/cycle3.py"
```

The initial mask stabilized in 46 rounds, then nine floating clipping
rounds. The first chain greedily advanced using words starting in
1 on both arms with total length through 29, comparing derivative
widths within a factor 12 for entry and branching within factor 11.
Overlaps were required at slack $10^{-10}$ with the frontier rounded
down on a $10^{-13}$ grid. A further run toward 4.52076 slowed at
4.5207259411662 and was stopped at about 8 CPU s. The repeated pair
of `12` insertions suggested the exact all-scales entry.

For the higher interval start at 4.5232 with prefixes `12` and `13`.
An initial implementation overpruned by using a parent upper bound
as a reason to reject descendants. That rule was removed. The trial
with length 23 stopped near 4.521750950780 and 4.524578880248.
Length 48, ratio factors 7 and 12, overlap $10^{-13}$ produced 14
leftward entries, reversed for replay, and 34 rightward entries.
Only the first 21 rightward ones are needed because the same pair
of rows 972 and 142 reappeared for the block `121311`. Testing the
three families at corners of independent denominator ranges gave
uniform offsets for all nonempty block prefixes.

### Status

The two replay commands passed. Integer incidence clipping used
21,046 proposals and retained 61,011 fragments, at most 78 pending
at one time. The separate three-plane calculation used 21,046
proposals, counting 770,512 pieces after its individual cell cuts
with peak 99. Different subdivision rules give different piece
counts. The latter took about 62 CPU s. The earlier 4.1 and `one`
languages still lack a strict cover here. Determining their interval
behavior and the true ordinary left endpoint remains open.
