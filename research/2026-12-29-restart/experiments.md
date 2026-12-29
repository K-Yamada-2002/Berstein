# Development log for 11 rules

29 December 2026 UTC. Base `0b625fc60ad8a61f70b95212ee6b1506af59470f`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
All runs were local, with one process at a time for the searches.
[Backstep tests](https://github.com/K-Yamada-2002/Berstein/blob/cc464af683090c17b986caa100a1ce412f16be89/research/2026-12-29-backstep/README.md) ·
[initial incomplete run](../2026-12-28-run/experiments.md) ·
[additional argument](argument.md).

These are tuning runs, not verification. Times are user + system
CPU seconds and the CPU limit where specified. The disposable tools
below are identified by their local names. The settings and commands
are included to distinguish them from subsequent checks.

## Inputs, diagnostic variants

```sh
d=research/2026-12-29-restart
r=work/run
w=work/restart
awk '$1=="fail"{print $2,$3,$4,$5,$6}' "$r/bench/f0.log" > "$w/full"
cmp "$w/full" "$d/pending.txt"
python3 -BS "$d/build_restart.py" "$w"
```

The first pass through the imports required renaming diagnostics and
modules that masked Python modules (including `types`, `build` and
`verify`). The `metadata` and `audit_input` checks, with Python 3.12.2
using `-BS`, took 2.28+.03/12 s, including the guard check.
The complete file contains 3,892 distinct alarms or cuts at 1,533
cells. Its 18,028 tests are indexed by (1-based line, variant).
Variants 1–7 occur for the sixth and ninth rules, 0 elsewhere.

`stage.py` inserted the diagnostic selector `sample`. Compile with
GNU C++ 14.2.0 `-std=c++17 -Wall -Wextra -O3`. Every sample, even
if successful on all its selected cases, terminates with status 1.
The two builds took 4.51+.36 and 4.56+.31/35 s. The latter includes
a cache of successful covers keyed by the full geometrical input.
Its generated source had SHA-256
`38b3e3c09bf95d6462e96ef82df66d2b018af59304399fc74eb98872048233d7`.

```sh
args=("$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
      "$r"/bench/p{0,1,2,3,4,5,6} research/2026-12-28-run/holes.txt "$d/pending.txt")
FROM=1 TO=2 SUBSET="$w/representatives" "$w/sample" "${args[@]}" < "$r/p1" \
    > "$w/s1" 2> "$w/s1.log"
```

Each input list is sorted by (line, variant).
`representatives` uses the first case in each of the 133 groups of
`sweep3`, with the eight negative rule indices restored. `s1` used
resolution 32, old depth 14, cutoff 4, landing protection enabled,
limits 320000 and 12500 per cover, 3400 groups, subdivision depth
17, added length 26, pivot depth 16, 3 shifts, rewind 10 from depth 0,
72000 early and 21000 late nodes, 1 late subdivision, trim 1600
from depth 1, ratio priority 7, 32000 boxes, 14 million visits,
extra nine shape iterations. Of 141 tests it left 83
(235.14+1.81/515 s). All eight negative tests passed.

`field.py` called `bfsx.py` for the first available failures during
`s1` with the lower endpoints of the shape ranges after the first
24 iterations, 24 ratio grid points excluding the right endpoint,
depth 56, 2000 nodes, 178 bits. This probe omits some constraints
and is not an interval check. With arguments
`3 305 358 361 370 375 467 534 detail358` (.8/6 s) the sampled depths
for 3 and 534 were at most 20, for 305 at most 30 and for 361
at most 24. For 358 the depths were 12–26 in 21 cases and 3
were unresolved at 56. Only cases already logged were read.

Extracting the final parameter box at the first failure of each of
the 83 tests gave 66 distinct boxes (`uniq1`). Three tests reached
a budget before printing such a box. `regions.py` changed the driver
to call `Task::cover` on each box directly with the stated history
intersection, and report limits and the first failing subdivision.
Build 4.57+.30/35 s. With `FROM=1 SUBSET="$w/uniq1"` and the same
input arguments, `u0` reached 320001 counted nodes on 53 of 66
cases; none completed the cover (24.01+.61/62 s).
This identified a cost issue, not a proof of a gap.

## Disregarding alarms without an ordinary continuation

`critical.py` adds the triggering path and residual to the cache key
and checks, for a noncompulsory alarm, whether the current height
could be realized with the whole residual and an ordinary extension
of the opposite path. Enclose opposite words up to length 10 at
the first split, 15 deeper, stopping with outer hulls at 240 calls
or when height uncertainty is already dominated by other variables.
Use the original settings above at stage 1. Stage 0 used
16,12,4, no local proof, limits 105000 and 6400, 1000 groups, split
13, added length 24, pivot depth 18, 2 shifts, rewind 8 from depth 0,
20000 and 9000 nodes, 1 late split, trim 900 from 2, priority 4,
10000 boxes, four million visits, no extra shape refinement.
The first build (.61+.11 s) needed a forward declaration of `Flag`;
rebuild 4.60+.28/35 s.

* `after1` is the set of 83 deferred in `s1`. `FROM=0 TO=1` on this
  list, `c0`, passed 16 of 83 (35.47+.47/150 s).
* Of the 67 left, select 1-based indices congruent to 1 mod 5, and
  also indices 2,3,4,8. `FROM=1 TO=2` on these 18, `c1`, passed
  5 (51.35+.78/122 s). The labels `c0,c1` here refer only to
  files under `work/restart`.

## Retrying earlier in a subdivision

Use the 19 boxes of `key` (the first 10 in `uniq1` and all with line
1576,2030,2080,2766,3401). Rewinding at the first box with
`TRACE=1 CAP=350000 EARLY=325000 RETRY=0 SUB=0 BACK=11 SOON=3 TRIM=1300`,
`regions` passed 2/19 (10.40+.45/62 s, `ua`). `tune`, build
4.66+.30/35 s, adds a stride at which to retry the rewind. Run
each configuration in one session with `FROM=1`, tuning only.
An independent box test can use any combination of valid offers.
`a1`, 18.27+.52/70 s, gave 9/19 by the union of the first six settings.
`a2` used only `tricky`, the 11 missed by e (19.27+.50/70 s).
`a3` used `high`, build 4.63+.29/35 s, on the same 11 (24.44+.52/71 s).
It increases the scale in a translated box by a power of two and
allows a retry with a different order of choosing the pivot.

After the letter, the values are visits, groups, split depth, extension,
pivot, turns, rewind, first, early, last, delay, trim, soon, priority,
stride, next budget, second arm first, descending pivot order,
optional number of retries and bits added, then number passed.
```text
a 375000 6000 18 24 18 2 10 0 27000 19000 1 1050 2 6 4 12000 0 0 | 6
b 375000 6000 19 24 18 2 10 2 33000 19000 1 1450 1 14 5 17500 1 1 | 7
c 375000 6000 16 24 18 2 11 0 70000 19000 1 2600 1 5 2 25000 1 0 | 6
d 375000 6000 18 22 14 1 9 3 14000 14000 0 900 3 10 2 7000 0 0 | 5
e 375000 6000 18 24 18 2 9 1 47000 17000 1 800 1 3 4 40000 1 1 | 8
f 375000 6000 17 24 14 2 11 1 47000 17000 1 1100 2 8 3 17000 0 1 | 6
g 725000 6300 34 31 19 3 10 1 40000 38000 2 1000 1 4 6 24000 1 1 | 1
h 725000 6300 34 29 21 3 11 1 40000 38000 1 1200 1 8 5 21000 0 0 | 2
i 725000 6300 35 32 24 3 8 1 40000 28000 1 1400 1 8 5 24000 0 1 | 0
j 725000 6300 27 30 22 2 12 1 60000 78000 2 2500 2 6 4 55000 1 1 | 2
k 920000 7800 29 37 20 3 10 1 40000 38000 1 1200 1 6 5 21000 0 0 1 11 | 3
l 920000 7800 29 37 18 3 9 1 47000 18000 1 800 1 3 4 40000 1 1 2 10 | 3
m 920000 7800 24 35 16 2 12 1 60000 78000 2 1500 2 6 4 44000 1 1 3 10 | 4
n 920000 7800 32 36 22 4 9 0 23000 32000 1 800 1 10 7 28000 0 0 1 10 | 3
```

`crossing.py` used `bfsx` on the first reported failure at split
depth with options e and g, using the endpoints and midpoint of
the ratio and the same three choices for both shapes jointly, depth
54 or 64, cap 3000 (.43+.03/12 and .44+.04/7 s).
For example, in e the two sampled arms for 305 had a donated band
by depth 30 at all nine samples, but for 594 a gap in the sampled
forward construction occurred at 15 and for 3401 at 1.
The latter had an old path that would itself read a prohibited digit
from the specific past being considered. No inference of a gap in
the spectra is possible from these data.

Returning to all old parental hands for each selected job,
`branch` (build 4.50+.15/35 s) combined the tests of `critical`
and `tune`. `d1` passed 25/67 deferred by `c0`
(119.17+1.19/285 s). `highQ` (build 4.58+.14/35 s)
added the higher precision and asked whether the ordinary hand
itself would have been possible from the particular two pasts.
```sh
FROM=1 TO=2 SUBSET="$w/afterC" \
  CAP=410000 MAX=5800 SUB=19 DEG=24 MID=18 TURNS=2 BACK=9 FIRST=1 EARLY=47000 RETRY=18000 DELAY=1 TRIM=800 SOON=1 PRIO=3 STRIDE=4 SECOND=40000 DIR=1 REV=1 SHORT=26000 TOTAL=12500000 \
  "$w/branch" "${args[@]}" < "$r/p1" > "$w/d1" 2> "$w/d1.log"
FROM=1 TO=2 SUBSET="$w/afterD" \
  CAP=590000 MAX=6000 SUB=22 DEG=35 MID=20 TURNS=3 BACK=10 FIRST=1 EARLY=38000 RETRY=36000 DELAY=1 TRIM=1100 SOON=1 PRIO=6 STRIDE=4 SECOND=23500 DIR=1 REV=0 SHORT=19500 TOTAL=14200000 WIDE=11 ALT=1 \
  "$w/highQ" "${args[@]}" < "$r/p1" > "$w/d2" 2> "$w/d2.log"
```

`d2` passed 8/42 (202.50+1.18/285 s). These were
(305,0),(534,0),(2080,7),(2326,7),(2691,0),(3401,0),(3403,0),(3462,0).
This latter variant was tested only on noncompulsory alarms. An old
path-dependent test requires a key including the old paths even if
a compulsory case is tried in future. The key was changed accordingly
for all subsequent runs.

## Revisiting difficult boxes

`targets.py` extracts the first printed box before a deferral, retaining
the old paths and swap. `points.py` recovers the actual paths and
their terminal menu from the alarm id. `clip` repeats the old hand
test after narrowing within such a box. `breadth` tries shallower
words first, with a queue of at most 3500 pairs. `scaled` additionally
divides both displacements by the square of the smaller continuant
in a long rewind, and encloses the whole old height range rather
than the residual when this is used.

The test files `mD` through `mK` below use the earlier layout after
the label, plus optional columns for breadth-first exploration
outside shifts (1 means yes) and the depth to start rescaling.
The diagnostic reads its file via `MATRIX`, e.g.

```sh
FROM=1 TO=2 SUBSET="$w/hardP" MATRIX="$w/mF" TRACE=1 \
  "$w/scaledtest" "${args[@]}" < "$r/p1" > "$w/a7" 2> "$w/a7.log"
```

* `d2.requests` has 29 records from the 34 deferrals of `d2`.
  `some` is the subset for 739 variant 1, 1646 and 2030.
  `hardP` selects lines 739,1646,2030,2635,765 plus (733,7).
  `rare` keeps only 739 and 2030 (5 jobs). `details` contains
  the eleven first leaf boxes reported on reaching the split limit
  using settings p of `a4`. These have *narrowed* residuals.
* `a4` used `cliptest` (5.01+.31/35 s) with matrices p,q,r on
  `d2.requests`. Passed 9,2,9 out of 29 (22.51+.58/62 s).
  `a5` repeated p, logging prior branches on `some` with
  `TRACE=1` (9.69+.44/35 s); none passed. `a6` with s–v and
  trace on `hardP` passed 3,5,4,4 of 9 (14.48+.53/59 s).
* `a7` used `scaledtest` (4.99+.30/35 s) with w–z and trace
  on `hardP`. Passed 5,3,4,5 of 9 (18.87+.52/69 s).
* `a8` used `rewardtest` (4.93+.28/35 s) and trace on `rare`.
  The last four columns are extra weights on 2 as in `weight`,
  then additionally on 2 from 16, 2 from 17, 3 from 31.
  Only (739,4) passed, for G0,2,3,4,5,7 (17.05+.51/58 s).
  Different weight choices cannot be combined in the same proof.
* `a9` used `scaledtest` without rewinds on `details`. The twelve
  h rows gave 7 of 11 with ascending and 5 with descending pivots
  (12.90+.60/49 s). `a10`, settings I1–3 on `hardP` with the same
  binary, passed 5,4,3 of 9 (18.48+.55/55 s). These tests explored
  depths only within `Arm`'s limit of 22 digits per side.
* `a11` used `baltest` (5.55+.32/35 s) with trace on `rare`.
  This considers the other arm's possible prefixes of continuant at
  most 160 if one arm reaches a stem, and tries different orders
  to expand incoming edges. The arm-order column of the J rows
  compares the denominator of each removed word (2), its square
  weighted by the ratio (3), multiplying or dividing that ratio by
  4 (4,5), also using the respective chart widths (6) or the old
  lengths (0). Only (739,4) passed, for each choice (17.27+.62/60 s).

Intermediate probes used `PYTHONPATH=work/backstep:work/restart` and
`python3 -BSu`. `zoomcut.py a4 d2 p` and `zoomcut.py a10 d2 I1`
repeated the projection test at three by three paired parameters
of each reached leaf (.48+.05 and .39+.03/12 s).
Some failed forward probes for 739 variant 4 reported gaps at
depth 21 in the **specified forward cylinders**.
`suffix.py 739 1646 2030` traced possible 10-digit pasts
(.30+.03/12 s), `counter.py 739 1646 2030` used the first such
pair and an approximate centre to compare earlier substitutions
to depth 26, cap 4500 (2.62+.07/10 s), and `worst.py` checked one
of the last pairs in `a5` to depth 22 (.44+.03/12 s).
For 739 variant 1 with the past `1211231213`/`2121311331`,
a choice three digits earlier depended on the ordinary state 32
being allowed to emit 3. With the first ten-digit past beginning
at state 48 of the 87-state machine, the ordinary state 32 was
represented by state 86, which could not emit 3. A separate
inspection of pasts of length up to 11 for states 48,86,84,64,40
(.46+.04/6 s) identified the earlier ban. This was motivation to
test the height again with fewer rules.

### Parameters of the diagnostic matrices

```text
p 260000 3900 19 25 18 2 10 1 45000 18000 1 1100 1 3 4 30000 1 1 0 10 0
q 320000 5000 23 34 20 3 11 1 32000 20000 1 1500 2 6 5 19000 0 0 0 10 0
r 310000 5500 25 29 14 4 10 0 35000 30000 2 800 1 8 4 23500 1 1 1 10 1
s 470000 7000 17 24 18 2 15 0 95000 80000 1 850 1 4 5 42000 1 1 0 9 0
t 470000 7000 18 24 18 2 18 0 100000 52000 1 1200 2 6 5 42000 0 1 0 9 1
u 720000 7000 21 27 16 2 20 1 155000 69000 0 650 2 5 3 72000 1 1 0 9 1
v 720000 7000 20 26 14 2 16 2 125000 69000 2 1900 1 3 4 48000 0 0 0 10 0
w 520000 8300 16 25 18 2 20 0 135000 84000 0 700 2 5 5 50000 0 1 0 9 1 10
x 520000 8300 16 25 18 2 22 0 155000 93000 1 1200 1 4 5 48000 1 0 0 10 0 11
y 850000 11000 17 24 18 2 21 0 350000 165000 0 900 1 4 6 120000 1 1 0 9 1 8
z 850000 11000 17 24 18 2 22 0 440000 170000 1 1300 2 5 5 128000 0 1 0 9 1 14
G0 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 30 140 0 0
G1 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 0 80 0 0
G2 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 4 95 20 0
G3 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 85 0 0 0
G4 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 12 100 225 0
G5 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 4 40 0 123
G6 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 0 0 0 78
G7 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 20 125 83 200
G8 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 4 0 0 0
G9 420000 9600 15 24 18 2 20 0 175000 65000 1 950 2 5 6 51000 0 1 0 9 1 11 0 0 0 0
h12-0 55000 2500 15 41 12 5 0 0 0 0 0 0 0 6 0 0 0 0 0 12 0 0
h12-1 55000 2500 15 41 12 5 0 0 0 0 0 0 0 6 0 0 0 1 0 12 0 0
h15-0 55000 2500 15 41 15 5 0 0 0 0 0 0 0 6 0 0 0 0 0 12 0 0
h15-1 55000 2500 15 41 15 5 0 0 0 0 0 0 0 6 0 0 0 1 0 12 0 0
h18-0 55000 2500 15 41 18 5 0 0 0 0 0 0 0 6 0 0 0 0 0 12 0 0
h18-1 55000 2500 15 41 18 5 0 0 0 0 0 0 0 6 0 0 0 1 0 12 0 0
h21-0 55000 2500 15 41 21 5 0 0 0 0 0 0 0 6 0 0 0 0 0 12 0 0
h21-1 55000 2500 15 41 21 5 0 0 0 0 0 0 0 6 0 0 0 1 0 12 0 0
h24-0 55000 2500 15 41 24 5 0 0 0 0 0 0 0 6 0 0 0 0 0 12 0 0
h24-1 55000 2500 15 41 24 5 0 0 0 0 0 0 0 6 0 0 0 1 0 12 0 0
h28-0 55000 2500 15 41 28 5 0 0 0 0 0 0 0 6 0 0 0 0 0 12 0 0
h28-1 55000 2500 15 41 28 5 0 0 0 0 0 0 0 6 0 0 0 1 0 12 0 0
I1 820000 8900 22 41 20 5 18 0 92000 49000 1 1100 2 4 5 26000 0 0 0 12 1 11
I2 880000 8900 22 40 15 4 18 0 125000 50000 1 1100 2 6 6 33000 0 1 1 12 1 12
I3 830000 7600 23 41 23 4 18 0 180000 52000 1 1200 2 6 4 22000 0 0 0 12 0 11
J2 710000 9200 19 37 19 4 20 0 145000 55000 1 900 2 5 5 47000 2 0 0 12 1 11
J3 710000 9200 19 37 19 4 20 0 145000 55000 1 900 2 5 5 47000 3 0 0 12 1 11
J4 710000 9200 19 37 19 4 20 0 145000 55000 1 900 2 5 5 47000 4 0 0 12 1 11
J5 710000 9200 19 37 19 4 20 0 145000 55000 1 900 2 5 5 47000 5 0 0 12 1 11
J6 710000 9200 19 37 19 4 20 0 145000 55000 1 900 2 5 5 47000 6 0 0 12 1 11
J0 710000 9200 19 37 19 4 20 0 145000 55000 1 900 2 5 5 47000 0 0 0 12 1 11
```

## Removing the first two rules

`peaks.py` used tail bounds .26 and .79 to estimate the source of
the high values (.09+.02/5 s, .08+.03/4 s, and a few strings
with preceding 23,33 and length-three extensions). `eased.py`
removed sources 30 and 31 jointly and separately in the second
rule, also in combination with the first, and tested removing
all sources except 33 or all of them in the second rule
(7.30+.07/12 s). `drop.py` used `sharp` to test the omission of
individual rules, then greedily in 0-based order
1,0,7,2,3,4,5,6,8,9,10, and removal of single sources after
retaining only rules 2 through 10 (.95+.03/13 s). The first
two were the only removable rules in this trial.

The combined nine rules passed `guard` (.99+.03/7 s).
The independent literal graph, omitting the first two entries
of `literal.OLD`, gave 142 states and 344 edges. It agreed with
the path graph on 144 reachable pairs and 350 transitions
(1.14+.03/8 s). These are checks on the height, not the cover.

`weaken.py` (1.31+.04/10 s) and `edges.py` (4.09+.04/13 s)
allowed one more digit before or after one of the prohibited
occurrences in the nine-rule model. Splitting by single predecessors
did not permit any removal this way. Greedily splitting by the next
digit allowed `2113121123` at state 13 with following 2 or 3.
The test based on the last two digits also allowed `21121311231`
at 30,31 followed by 13. Both trials still had upper endpoint
4.3113500554525703582753… in `sharp`. Additional trials
(.63+.03/6 s) dropped the index sets ∅, 0, 1, 0+1, 0+1+10,
1+10, 10, 0+1+8, 8, 0+1+8+10 separately. Dropping 10 raises
the cap to 4.31157503880… on its own or 4.31158210765…
if 1 is also removed. The test for 8 gave 4.31157660715…
with or without removing 0 and 1.

`smalltest` (5.55+.32/35 s) simply omitted 0 and 1 in the language
for the new hands. `a12` reran p,q,r,I1 on `d2.requests`
(30.91+.72/66 s): 15,9,14,20 out of 29; union 23. `small`,
the full parental scan of each sampled alarm (5.38+.31/35 s),
was tested as follows.

```sh
FROM=0 TO=1 SUBSET="$w/afterH" \
  TIGHT=1 CAP=390000 MAX=5000 SUB=18 DEG=26 MID=18 TURNS=2 BACK=17 FIRST=0 EARLY=62000 RETRY=27000 DELAY=1 TRIM=850 SOON=2 PRIO=5 STRIDE=5 SECOND=27500 DIR=0 REV=1 SHORT=15000 TOTAL=6800000 WIDE=12 ALT=0 PRE=1 HIST=11 \
  "$w/small" "${args[@]}" < "$r/p1" > "$w/e1" 2> "$w/e1.log"
FROM=1 TO=2 SUBSET="$w/afterS" \
  CAP=770000 MAX=8000 SUB=22 DEG=39 MID=21 TURNS=4 BACK=18 FIRST=0 EARLY=109000 RETRY=39000 DELAY=1 TRIM=1150 SOON=2 PRIO=4 STRIDE=5 SECOND=21000 DIR=0 REV=0 SHORT=19500 TOTAL=18000000 WIDE=12 ALT=0 PRE=1 HIST=11 \
  "$w/small" "${args[@]}" < "$r/p1" > "$w/e2" 2> "$w/e2.log"
```

`afterH` contains the 34 left in `d2`. `e1` passed (739,4),
(1016,4),(2632,1),(2635,1) (62.57+.69/162 s). `afterS` is
the remaining 30. The new graph allows **more pasts**, so a full
verification has to recheck even the successes of the previous
algorithm.

`e2` covered 4/30, namely (3,0),(733,1),(2241,1),(3548,1)
(211.13+1.61/360 s). Call the remaining 26 `afterT`.
`g9.py` derived the reduced graph and its shape bounds (.52+.03/5 s).
`a13` (`freetest`, build 7.05+.49/35 s) used four ordinary
levels for a compatibility check with the pending residuals at
the **landing** in place of a plain rank test. The two settings
covered 15 and 20 of the 29 boxes, union 23 (20.67+.74/77 s).
`a14` (`lextest`, build 5.60+.33/35 s) tried strictly increasing
the pair of digit strings in lexicographic order, with the first
physical arm fixed independently of the current sorting by width.
For the seven boxes (739,1),(739,2),(739,7),(1016,7),(2030,0),
(2621,0),(2766,0), only (739,1) passed, for
231-2,321-2,312-2,213-1,123-1. No ordering even passed both
orientations on one case (21.17+.74/65 s).

```sh
FROM=1 TO=2 SUBSET="$w/d2.requests" MATRIX="$w/mL" \
  "$w/freetest" "${args[@]}" < "$r/p1" > "$w/a13" 2> "$w/a13.log"
FROM=1 TO=2 SUBSET="$w/rare9" MATRIX="$w/mM" \
  "$w/lextest" "${args[@]}" < "$r/p1" > "$w/a14" 2> "$w/a14.log"
```

`mL` used p,I1 as before. `mM` used
`325000 5600 15 30 18 3 17 0 108000 42000 1 850 2 5 5 24500 0 0 0 12 1 11`
followed by each of the six permutations of 123 and 1 or 2.
These tests on seven or 29 individual boxes give no general exclusion.

## Stratifying the old responses

Try an ordinary old hand whose answer is already justified (or in one
control experiment, just assume all answers outside the sample).
`given.py` added this option after trying direct avoidance.
`reuse` (build 5.58+.35/35 s) used the reduced graph above for
substitutions. `u1` assumed all other responses, blocking only
the cells of `afterT`. It passed 26/26 (17.75+.50/99 s).
`u2` blocked **all** 1,533 incomplete cells and passed 0/26
(26.91+.56/98 s). This motivated the new check in layers.

```sh
for mode in u1 u2
do
  if [ "$mode" = u1 ]; then export GIVEN=1; else unset GIVEN; fi
  FROM=0 TO=1 SUBSET="$w/afterT" \
    TIGHT=1 CAP=170000 MAX=1300 SUB=14 DEG=24 MID=18 TURNS=2 BACK=10 FIRST=0 EARLY=22000 RETRY=13000 DELAY=1 TRIM=950 SOON=1 PRIO=5 STRIDE=4 SECOND=9000 DIR=0 REV=0 SHORT=8800 TOTAL=3000000 WIDE=10 ALT=0 PRE=1 HIST=11 \
    "$w/reuse" "${args[@]}" < "$r/p1" > "$w/$mode" 2> "$w/$mode.log"
done
FROM=0 TO=2 "$w/peel" "${args[@]}" < "$r/p1" > "$w/peelA" 2> "$w/peelA.log"
FROM=0 TO=2 "$w/layer" "${args[@]}" < "$r/p1" > "$w/layerA" 2> "$w/layerA.log"
awk '$1=="defer"&&$2==1{print $3,$4}' "$w/layerA.log" > "$w/layer2"
```

Both full trials used only the original 11-rule system, no
substitutions and no local protection, shape mesh 16, cutoff 4.
At each pass the blocked cells are computed from the entire pending
list at the start. `peel` (build 3.82+.30/35 s) blocked whole
cells and used (depth,box limit) = (10,880),(12,2500). The
counts were 18,028 → 12,938 → 12,900 (64.0+4.13/510 s).
`layer` (build 3.77+.28/35 s) used (12,3300) twice, blocking
only when a pending test could actually be triggered by this hand.
It gave 18,028 → 12,899 → 12,899 (78.26+4.34/139 s).
The second pass was unnecessary for this configuration.

## Reusing the responses before changing a finite past

For `suite` return to the 11-rule automaton throughout.
First try to cover the preimage by escape hands, then by previously
settled ordinary hands as in `layer`. In the remaining region also
try the new substitutions. With `BACK=0` even the substitutions
leave all physical digits unchanged up to the current boundary.
A diagnostic subset is presumed to be the *whole* list of outstanding
tests when determining previously settled responses. Thus only a run
on the actual remaining list or a superset can be used in a replay.

```sh
FROM=0 TO=1 SUBSET="$w/layer2" \
  TIGHT=1 CAP=5400 MAX=120 SUB=2 DEG=14 MID=0 TURNS=0 BACK=0 FIRST=0 EARLY=0 RETRY=0 DELAY=0 TRIM=900 SOON=1 PRIO=6 STRIDE=0 SECOND=0 DIR=0 REV=0 SHORT=4700 TOTAL=180000 BOX=1600 WIDE=0 ALT=0 PRE=0 HIST=11 \
  "$w/suite" "${args[@]}" < "$r/p1" > "$w/f1" 2> "$w/f1.log"
awk '$1=="defer"{print $3,$4}' "$w/f1.log" > "$w/level3"
FROM=0 TO=1 SUBSET="$w/level3" \
  TIGHT=1 CAP=32000 MAX=400 SUB=7 DEG=24 MID=18 TURNS=2 BACK=0 FIRST=0 EARLY=0 RETRY=0 DELAY=0 TRIM=900 SOON=1 PRIO=6 STRIDE=0 SECOND=0 DIR=0 REV=0 SHORT=7500 TOTAL=340000 BOX=4200 WIDE=0 ALT=0 PRE=0 HIST=11 \
  "$w/suite" "${args[@]}" < "$r/p1" > "$w/f2" 2> "$w/f2.log"
```

`f1` gave 12,899 → 7,693 (112.05+2.08/470 s).
`f2` was interrupted at its 465 s CPU limit (462.50+3.50,
status 152). The last full block was 5,600 with 3,488 deferred.
**No** successes of `f2` are carried into the next check.

`agree` (build 5.93+.33/35 s) tests compatibility of histories
and of shape enclosures in the old-hand step. At each incoming vertex
of the new cover it also checks the ordinary source of the applicable
history or activation. `PICK` is applied only **after** setting up
all the blocks. Select deferrals 6,36,...,2796 (1-based) from `f2`.

```sh
awk '$1=="defer"{++u;if(u%30==6 && u<=2820)print $3,$4}' \
    "$w/f2.log" > "$w/base94"
FROM=0 TO=1 SUBSET="$w/level3" PICK="$w/base94" \
  TIGHT=1 CAP=16000 MAX=1100 SUB=3 DEG=15 MID=0 TURNS=0 BACK=9 FIRST=0 EARLY=13000 RETRY=0 DELAY=0 TRIM=300 SOON=1 PRIO=6 STRIDE=0 SECOND=0 DIR=0 REV=0 SHORT=8500 TOTAL=255000 BOX=1600 WIDE=0 ALT=0 PRE=0 HIST=11 \
  "$w/agree" "${args[@]}" < "$r/p1" > "$w/b1" 2> "$w/b1.log"
FROM=0 TO=1 SUBSET="$w/level3" PICK="$w/base94" \
  TIGHT=1 CAP=69000 MAX=1700 SUB=8 DEG=19 MID=15 TURNS=1 BACK=10 FIRST=0 EARLY=47000 RETRY=0 DELAY=0 TRIM=660 SOON=1 PRIO=6 STRIDE=0 SECOND=0 DIR=0 REV=0 SHORT=10500 TOTAL=480000 BOX=3400 WIDE=0 ALT=0 PRE=1 HIST=11 \
  "$w/agree" "${args[@]}" < "$r/p1" > "$w/b2" 2> "$w/b2.log"
```

Allowing previous digits to change raised the number of successes
in this sample to 82/94 in `b1` (10.73+.41/126 s) and 87/94 in
`b2` (11.84+.49/92 s). For both tests, `level3` still blocked
all 7,693 corresponding cases. The new control script then dispensed
with the sampling step.

## Successive full lists

```sh
FROM=0 TO=1 SUBSET="$w/level3" \
  TIGHT=1 CAP=16000 MAX=1100 SUB=3 DEG=15 MID=0 TURNS=0 BACK=9 FIRST=0 EARLY=13000 RETRY=0 DELAY=0 TRIM=300 SOON=1 PRIO=6 STRIDE=0 SECOND=0 DIR=0 REV=0 SHORT=8500 TOTAL=255000 BOX=1600 WIDE=0 ALT=0 PRE=0 HIST=11 \
  "$w/agree" "${args[@]}" < "$r/p1" > "$w/g1" 2> "$w/g1.log"
awk '$1=="defer"{print $3,$4}' "$w/g1.log" > "$w/h2"
FROM=0 TO=1 SUBSET="$w/h2" \
  TIGHT=1 CAP=69000 MAX=1700 SUB=8 DEG=19 MID=15 TURNS=1 BACK=10 FIRST=0 EARLY=47000 RETRY=0 DELAY=0 TRIM=660 SOON=1 PRIO=6 STRIDE=0 SECOND=0 DIR=0 REV=0 SHORT=10500 TOTAL=480000 BOX=3400 WIDE=0 ALT=0 PRE=1 HIST=11 \
  "$w/agree" "${args[@]}" < "$r/p1" > "$w/g2" 2> "$w/g2.log"
awk '$1=="defer"{print $3,$4}' "$w/g2.log" > "$w/h3"
FROM=0 TO=1 SUBSET="$w/h3" \
  TIGHT=1 CAP=170000 MAX=1300 SUB=14 DEG=25 MID=18 TURNS=2 BACK=10 FIRST=0 EARLY=22000 RETRY=13000 DELAY=1 TRIM=950 SOON=1 PRIO=5 STRIDE=4 SECOND=9000 DIR=0 REV=0 SHORT=8800 TOTAL=2200000 WIDE=0 ALT=0 PRE=1 HIST=11 BOX=10000 \
  "$w/agree" "${args[@]}" < "$r/p1" > "$w/g3" 2> "$w/g3.log"
```

`g1` reduced the list from 7,693 to 1,689 tests on 708 original
lines and 376 cells (242.73+2.20/734 s). Counts by rule, using
zero-based indices, were 1:7, 5:680, 7:1, 8:769, 9:25, 10:207.
The two incompatible-history checks rejected 47,406,957 and
25,606,713 possible obstructions. This does not count distinct
histories. No vertex was omitted by the new `accepts` test.


`g2` left 593 tests on 362 lines and 224 cells (290.24+2.86/540 s).
`g3` left 353 tests on 212 lines and 156 cells (322.70+3.20/785 s).
All 26 cases of `tailsU` were still among the deferrals.

```sh
awk '$1=="defer"{print $3,$4}' "$w/g3.log" > "$w/h4"
FROM=1 TO=2 SUBSET="$w/h4" \
  TIGHT=1 CAP=340000 MAX=5300 SUB=17 DEG=28 MID=18 TURNS=3 BACK=16 FIRST=0 EARLY=86000 RETRY=33000 DELAY=1 TRIM=900 SOON=2 PRIO=4 STRIDE=5 SECOND=26500 DIR=0 REV=0 SHORT=15000 TOTAL=3900000 BOX=10500 WIDE=10 ALT=0 PRE=1 HIST=11 \
  "$w/agree" "${args[@]}" < "$r/p1" > "$w/g4" 2> "$w/g4.log"
awk '$1=="defer"{print $3,$4}' "$w/g4.log" > "$w/h5"
```

`g4` left 287 tests on 174 lines and 132 cells, 354.08 CPU seconds
at a 900 s limit. These involved 24 reported parents and included all
26 cases of `tailsU`. Counts by rule were 1:2, 5:72, 8:162, 10:51.
The `g` series **did not prove the 11-rule inclusion**. A first
fixed-settings build through `g3` (6.52+.59/35 s) was not run.

## Is the requirement on net weight too strong?

`python3 -BS "$w/firstq.py" g4` (5 s limit) collected the first
logged stuck box per parent, excluding budget stops without a box.
The 19 examples are in `g4.first`. `delta` (build 5.87+.40/35 s)
runs the `baltest` trials with one extra field. Zero is the normal
strict weight increase. For a pair with at least one divergent
replacement, 1 also accepts arbitrary weights, 2 and 3 accept
nondecreasing or increasing total digit length, 4 also accepts equal
weight. Nonzero modes are diagnostics only.

```sh
for entry in a15:mN a16:mO a17:mS
do
  name=$entry
  TRACEOPT=()
  if [ "$name" = a17:mS ]; then TRACEOPT=(TRACE=1 CASE=739); fi
  env FROM=1 TO=2 SUBSET="$w/g4.first" MATRIX="$w/${entry#*:}" "${TRACEOPT[@]}" \
    "$w/delta" "${args[@]}" < "$r/p1"
done
```

Use the following matrix rows, in the same order as the earlier
tests with the final diagnostic field as above. `mN` uses the
first row with last field 0,1,3,2,4 in order, `mO` the last
three, `mS` only O0. `mR` below uses N0 and O1.

```text
N0 320000 4100 15 25 18 2 10 0 86000 30000 1 1000 1 4 5 27000 0 0 0 10 1 11 0
O0 880000 11000 17 27 18 2 18 0 200000 46000 1 500 1 4 5 60000 0 0 0 10 1 11 0
O1 880000 11000 17 27 18 2 18 0 200000 46000 1 1900 1 4 5 60000 2 0 0 10 1 11 0
O2 880000 11000 17 27 18 2 18 0 200000 46000 1 1900 1 4 5 60000 0 1 0 10 1 11 0
```

All five `a15` modes returned 5/19 (23.45+.87/77 s). `a16`
gave 6,8,7 of 19 (32.87+.88/109 s). The trace in `a17` still
missed both cases at 739 (10.16+.78/45 s).
A rough scan of single occurrences and their continuations then
led to the [classification by surrounding digits](https://github.com/K-Yamada-2002/Berstein/blob/cc464af683090c17b986caa100a1ce412f16be89/research/2026-12-29-contexts/README.md).
See its [log](https://github.com/K-Yamada-2002/Berstein/blob/cc464af683090c17b986caa100a1ce412f16be89/research/2026-12-29-contexts/experiments.md) also.

## Conditions on the next three digits

`imports.py` (.07+.02/5 s) used a file of ordinary starting states
and whole forbidden words for the graph in `delta` and `agree` alone,
giving `extdelta` and `extagree` (5.41+.37 and 5.77+.39/35 s to build).
An active suffix with no certified rank budget disallows a restart
at that state. `pivot.py` (.64+.02/6 s) built the variants `l8` and
`l10` from the earlier eight and ten rules, `la,lb,lc,ld` from
the eleven by removing respectively 11, 9, 10, and 9+10, using
1-based numbering here. `le,lf` use rules 1–8 of `l8` and 9–10
of the eleven, `lh` uses only 6. `li` is a control with 22 copies
of 1 forbidden after 16, `lx` the unmodified eleven.
These trials use `sharp` enclosures only as estimates.

`split.py` takes the 11 rules as the starting set, keeps the
occurrences also prohibited in `l8`, and greedily replaces each
other occurrence by restrictions on its continuations. At each split
try removing one extension at a time if the height remains below
the requested threshold, then try another digit on the retained
extensions. The run `python3 -BS "$w/split.py" 5751.3 5000.3 4570.3 4000.3`
for thresholds 4.3115751, 4.3115000, 4.3114570 and 4.3114000 with up
to three extra digits hit the CPU limit (21.92+.09/22 s).
Only the first two outputs were obtained. Rechecking both took
.56+.03/6 s. Their estimates, in order, were 4.3115750388012588892
and 4.3114996649429975224. Results at the other thresholds are unknown.

```sh
for i in le l8 li s5751.3 s5000.3
do
  env FROM=1 TO=2 SUBSET="$w/g4.first" MATRIX="$w/mR" LANGUAGE="$w/$i" \
    "$w/extdelta" "${args[@]}" < "$r/p1"
done
```

|Trial|Language|N0|O1|CPU, 63 s limit per language|
|---|---|---:|---:|---:|
|a18|le|11|12|15.08+.55|
|a18|l8|19|19|9.86+.51|
|a18|li|19|19|9.50+.38|
|a19|s5751.3|19|19|10.33+.58|
|a19|s5000.3|12|14|14.10+.47|

The successful `s5751.3` sample motivated a pilot on `h5`. Use
[the specified graph](post.py), first with unchanged focus, then
also test the common suffix after the original alarm. `narrow.py`
(.09+.04/5 s) produced `revagree` (5.50+.37/35 s).

```sh
FROM=0 TO=1 SUBSET="$w/h5" \
  LANGUAGE="$w/s5751.3" TIGHT=1 CAP=96000 MAX=2000 SUB=9 DEG=21 MID=16 TURNS=2 BACK=11 FIRST=0 EARLY=46000 RETRY=12000 DELAY=1 TRIM=840 SOON=1 PRIO=5 STRIDE=5 SECOND=13500 DIR=0 REV=1 SHORT=13000 TOTAL=960000 BOX=5200 WIDE=10 ALT=0 PRE=1 HIST=11 \
  "$w/extagree" "${args[@]}" < "$r/p1" > "$w/e3" 2> "$w/e3.log"
awk '$1=="defer"{print $3,$4}' "$w/e3.log" > "$w/rem3"
FROM=1 TO=2 SUBSET="$w/rem3" \
  LANGUAGE="$w/s5751.3" TIGHT=1 CAP=375000 MAX=5000 SUB=16 DEG=27 MID=18 TURNS=3 BACK=16 FIRST=0 EARLY=93000 RETRY=34000 DELAY=1 TRIM=920 SOON=1 PRIO=4 STRIDE=5 SECOND=24000 DIR=0 REV=0 SHORT=16000 TOTAL=5540000 BOX=13100 WIDE=11 ALT=0 PRE=1 HIST=11 \
  "$w/revagree" "${args[@]}" < "$r/p1" > "$w/e4" 2> "$w/e4.log"
```

The pilots reduced 287 to 80 and then 0 on this subset (87.95+1.55/318 s
and 44.53+.66/304 s). This result cannot be carried over to the whole
table. The tests before `h5` assumed a different restriction on the
past. The first pass of `layer` above does not use the changed graph,
so we went back to all 12,899 remaining tests after that pass.

## Returning to the common input

Base for the implementation of the specialized check
`4c27feb4b0b15153e69b5dc7d2ef20ae2795a6ca`.
The direct graph inspection (1.00+.03/7 s), quadratic evaluation
(.56+.03/4 s), check of preceding ordinary states (.52+.03/4 s)
and literal comparison (1.62+.11/8 s) led to `post.py`
(1.86+.05/12 s). It confirms all 180 paired states, 442
transitions and 77 directed height candidates, with just two ties.
`fresh.py` (.08+.02/5 s) prepared an initial version of the headers.
Fixed a quoting error in the local driver for settings. The stale
build (6.06+.44/35 s) was not run. Intermediate source generation
took .59+.03 and .58+.02/6 s. `prespec` built with the expansion
list and full vertex comparison (6.44+.20/35 s).

```sh
FROM=0 TO=1 SUBSET="$w/layer2" \
  LANGUAGE="$w/s5751.3" TIGHT=1 CAP=16000 MAX=1100 SUB=3 DEG=15 MID=0 TURNS=0 BACK=9 FIRST=0 EARLY=13000 RETRY=0 DELAY=0 TRIM=300 SOON=1 PRIO=6 STRIDE=0 SECOND=0 DIR=0 REV=0 SHORT=8500 TOTAL=255000 BOX=1600 WIDE=0 ALT=0 PRE=0 HIST=11 \
  "$w/revagree" "${args[@]}" < "$r/p1" > "$w/v1" 2> "$w/v1.log"
awk '$1=="defer"{print $3,$4}' "$w/v1.log" > "$w/lv2"
FROM=0 TO=1 SUBSET="$w/lv2" \
  LANGUAGE="$w/s5751.3" TIGHT=1 CAP=69000 MAX=1700 SUB=8 DEG=19 MID=15 TURNS=1 BACK=10 FIRST=0 EARLY=47000 RETRY=0 DELAY=0 TRIM=660 SOON=1 PRIO=6 STRIDE=0 SECOND=0 DIR=0 REV=0 SHORT=10500 TOTAL=480000 BOX=3400 WIDE=0 ALT=0 PRE=1 HIST=11 \
  "$w/revagree" "${args[@]}" < "$r/p1" > "$w/v2" 2> "$w/v2.log"
```

`v1` left 1,798 tests (329.50+4.56/850 s).


```sh
awk '$1=="defer"{print $3,$4}' "$w/v2.log" > "$w/lv3"
FROM=0 TO=1 SUBSET="$w/lv3" \
  LANGUAGE="$w/s5751.3" TIGHT=1 CAP=96000 MAX=2000 SUB=9 DEG=21 MID=16 TURNS=2 BACK=11 FIRST=0 EARLY=46000 RETRY=12000 DELAY=1 TRIM=840 SOON=1 PRIO=5 STRIDE=5 SECOND=13500 DIR=0 REV=1 SHORT=13000 TOTAL=960000 BOX=5200 WIDE=10 ALT=0 PRE=1 HIST=11 \
  "$w/revagree" "${args[@]}" < "$r/p1" > "$w/v3" 2> "$w/v3.log"
awk '$1=="defer"{print $3,$4}' "$w/v3.log" > "$w/lv4"
FROM=1 TO=2 SUBSET="$w/lv4" \
  LANGUAGE="$w/s5751.3" TIGHT=1 CAP=375000 MAX=5000 SUB=16 DEG=27 MID=18 TURNS=3 BACK=16 FIRST=0 EARLY=93000 RETRY=34000 DELAY=1 TRIM=920 SOON=1 PRIO=4 STRIDE=5 SECOND=24000 DIR=0 REV=0 SHORT=16000 TOTAL=5540000 BOX=13100 WIDE=11 ALT=0 PRE=1 HIST=11 \
  "$w/revagree" "${args[@]}" < "$r/p1" > "$w/v4" 2> "$w/v4.log"
awk '$1=="defer"{print $3,$4}' "$w/v4.log" > "$w/lv5"
FROM=1 TO=2 SUBSET="$w/lv5" \
  LANGUAGE="$w/s5751.3" TIGHT=1 CAP=490000 MAX=6000 SUB=18 DEG=27 MID=18 TURNS=3 BACK=16 FIRST=0 EARLY=93000 RETRY=34000 DELAY=1 TRIM=920 SOON=1 PRIO=4 STRIDE=5 SECOND=24000 DIR=0 REV=0 SHORT=16000 TOTAL=19500000 BOX=41000 WIDE=11 ALT=0 PRE=1 HIST=11 \
  "$w/revagree" "${args[@]}" < "$r/p1" > "$w/v5" 2> "$w/v5.log"
```

|trial|tested|deferred|CPU and limit|
|:--|--:|--:|:--|
|`v2`|1798|462|272.39+3.02/729|
|`v3`|462|176|184.96+1.71/621|
|`v4`|176|1|135.79+1.36/725|
|`v5`|1|0|15.05+.52/88|

In `v4` line 2892 with variant 0 ran into the per-test budget
(5,542,834 visits, limit 5,540,000). This is a deferral, not an
exclusion. In `v5` the same test was completed. As before, the exit
status 1 of the diagnostic tool is intentional even on the last set.

## Frozen sources

Transferred all six passes to the settings in [restart.hpp](restart.hpp).
The generated sources in `build_restart.py` gave the following SHA-256
values (.51+.02 and .52+.03/6 s).

* Standard `58f5e3d8bbbf9ae2b5f6cbb5fae0f34e7b6c03aa6819c866a6038cc051922fb6`.
* Cross `d667d66f9bb837c4216aed05049e495e58a8552c6c9db4a7d170a52d51e1835e`.

On the archived `f0` data an initial check of the unresolved list
(.11+.04/12 s) misread its final message `unresolved atoms` as a
pair of integers. After checking that line separately, all data and
the pending list matched (2.31+.04/12 s). In the full verification
below we regenerate the data as well.

## Complete replay

With working base `7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50`
and the new files here, locally on 2026-12-29 UTC.
Use `CACHE=/private/tmp/berstein-lift-1225` from the prior
[fixed-rank replay](../2026-12-28-escape/README.md#7-再現).
The executable `work/escape/cxx` in these commands denotes the local
GNU compiler wrapper, using `g++-14` 14.2.0 with
`-isysroot /Library/Developer/CommandLineTools/SDKs/MacOSX13.3.sdk`
and `-mmacosx-version-min=13.0`. The linker gave the same library
deployment-target warning as in the earlier checks.
The supplement and the full original replay were run sequentially.
Separate bounded follow-up diagnostics did not contribute to either.

```sh
set -eo pipefail
d=research/2026-12-29-restart
w=work/restart
(ulimit -t 7700; CXX=work/escape/cxx python3 -BS "$d/restart.py" \
    --cached-ranks "$CACHE" > "$w/exact.json" 2> "$w/exact.log")
cmp "$w/exact.json" "$d/verification.json"  # initial receipt, before cross revision
shasum -a256 "$w/exact.json"
(ulimit -t 11; python3 -BS "$d/post.py" > "$w/post.final")
(ulimit -t 18; python3 -BS "$d/restart.py" --audit)
```

The full computation took 5794.75+77.13 CPU seconds for 5998.84 s
elapsed. Exit status 0. The result SHA-256 is
`5e9159822141599a727e9981d8ed415af2c8ae30a351e9a184a5b5e8014bde85`.
The supplement reached the ends of passes 0–5 at 52.23, 370.10,
632.07, 813.21, 948.60, 954.25 child CPU seconds.
The last outstanding test in pass 4 was (2892,0) again.
Over all passes, 242,617 of 458,083 attempted changes of past
were certified. The greatest rewind on either single arm was 16.
The separate run of `post.py` took 2.33+.06 s. It gave the same
two extremal terms as the full result.

The later part of `restart.py` compared the 11-rule input, forward
test, reverse test, raw partial output, list of unresolved cells,
and list of all unhandled alarms and cuts in their original order.
The inner executable is **required** to return 1 with the expected
`unresolved atoms` message, matching all those checks. The original
calculation on its own remains incomplete. The combined result is
only for the specialized rules described in the [argument](argument.md).

## Independent sweep on the second visit

The initial saved record passed `--audit` (5.22+.04/18 s).
The cross build was then tried with

```sh
(ulimit -t 5200; CXX=clang++ python3 -BS "$d/restart.py" \
   --cached-ranks "$CACHE" --pending-only --cross --sanitize \
   > "$w/cross.json" 2> "$w/cross.log")
```

The first run **failed** at `different sweep` (68.51+1.72 s).
The imported comparison from the fractional-cut experiment
assumed every matching whole-cell landing cut had to be
absent. This is a valid test in the first visit, but the
new second visit explicitly allows whole cuts whose responses
were already certified. The ordinary checker was unchanged.

To reproduce the first difference we generated the initial
cross file (`build_restart.py "$w/audit1" --cross`, .55+.02/8 s).
Temporary `python3 -BS "$w/trace_sweep.py"` (.01+.01/38 s)
inserted print statements before the sweep comparison,
at each landing, and before each test. Then

```sh
u=work/run
g=research/2026-12-28-run
(ulimit -t 38; work/escape/cxx -std=c++17 -O3 -Wall -Wextra \
    "$w/audit1/trace.cpp" -o "$w/audit1/trace")
(ulimit -t 38; "$w/audit1/trace" \
    "$CACHE/chart" "$CACHE/rows" "$CACHE/bres" "$CACHE/lowres" \
    "$u"/bench/p{0,1,2,3,4,5,6} "$g/holes.txt" "$d/pending.txt" \
    < "$u/p1" > "$w/audit1/out" 2> "$w/audit1/log")
```

Build 6.41+.41 s and expected exit 1 in 8.87+.57 s.
Line 1 variant 7, landing call 5,223, parent states 12 and 38,
rank 20, indices 2884 and 0, bin 109, second visit, parent
history 86 on arm 1. At row 1367087 cell 112 the input in
units of 1/1024 was [113664,211968]. The old sweep removed
[114688,115712] due to histories 2,17,32,46,60, each a whole
cut. The main path subtracted only [115092,115104] and
[115092,115111] due to histories 74 and 86. It returned
[113664,115092] and [115111,211968]. None of the seven cuts
in that row was in the pending list. The ordinary and the
second-visit rules intentionally differ.

In the revised `check_reuse` keep the original sweep for all
source and first-visit tests. On second visits compare the
fractional subtraction at `trim`, and [separately check](repeat.hpp)
all offered rows against **every pending test** for that row
using digits and state sets before the bit and prefix reductions.
Also check axes and ranks. Count the whole cuts reached on second
visits so this distinction is actually exercised.

The standard build remained
`58f5e3d8bbbf9ae2b5f6cbb5fae0f34e7b6c03aa6819c866a6038cc051922fb6`.
The second cross build was
`7fbf5fd7a0114cc72048f726b85761173d28eb04ed1f4bcee6f94df070da2e51`
(.53+.03 and .52+.02/7 s). Use the command above with `cross2`
as output stem. Clang warned twice about capturing a structured
binding in a C++17 lambda in the count of matching whole cuts.

The second cross run, 05:54:27–06:31:16 UTC, returned 0
in 2165.38+15.56/5200 s, elapsed 36:46.95. The end times
in the supplement were 129.297, 822.578, 1445.85, 1860.13,
2123.75 and 2134.03 CPU seconds. The second-visit check
reported 135,916,840 visits, 337,264,586 comparisons,
1,934,943 hits and 781,746 whole-cut matches. The older
cross-check counters were 168053, 70237935, 16578, 6176824.
Checked the result against the first complete run with only
the changed cross-build hash replaced, including all digit
guards and per-round fields. SHA-256 of the second receipt
`9887d53677771a30eaa3f4c8e02e49c814c567281b58999e975f8a4a032dcd6e`.
Copying that record to `verification.json` and calling `--audit`
gave a match in 4.67+.05/22 s.

## C++17 source for review

With working base `7c2047416fd4dc6be6ecafc768bd53571e34820b`
replace just the three-line `any_of` count of whole matches with
an explicit loop and break. Also let the specialization generator
take an optional module for other guards, with the same default.
No change to the ordinary generated code. The only difference
in the cross file against the preceding version was the three-line
replacement. The new cross-build hash was
`5507ece172973ab23f7704e9c5fd274feb28c6b70478b29d03e43e78add9507e`.

```sh
mkdir -p "$w/audit3"
(ulimit -t 12; python3 -BS "$d/build_restart.py" "$w/audit3" &&
    python3 -BS "$d/build_restart.py" "$w/audit3" --cross)
(ulimit -t 22; clang++ -std=c++17 -Werror=c++20-extensions \
    -fsyntax-only "$w/audit3/supplement.cpp")
(ulimit -t 2430; CXX=work/escape/cxx python3 -BS "$d/restart.py" \
    --cached-ranks "$CACHE" --pending-only --cross \
    > "$w/cross3.json" 2> "$w/cross3.log")
python3 -BS - "$w/exact.json" "$w/cross2.json" "$w/cross3.json" <<'PY'
import json, sys
a, b, c = [json.load(open(s)) for s in sys.argv[1:]]
for record in [a, b]:
    assert record["checker_sha256"][0] == c["checker_sha256"][0]
    record["checker_sha256"][1] = c["checker_sha256"][1]
    assert record == c
PY
cmp "$w/cross3.json" "$d/verification.json"
(ulimit -t 22; python3 -BS "$d/restart.py" --audit)
```

Generation about .51+.02 s each, syntax check .65+.19 s.
The comparison applies only to the change of a separate
cross-check. With the final files here the ordinary replay
in the [instructions](README.md#再現) includes the final cross
hash and should compare directly.

Final GNU run 06:31:55–06:51:25 UTC, 1150.68+10.43/2430 s,
elapsed 19:30.69. Exit 0. Last three end times 944.647,
1104.91 and 1112.04 child CPU seconds. The last defer was
(2892,0) at the end of pass 4. Both groups of cross counters
agreed exactly with the second run. The three-way comparison
above passed and the saved result has SHA-256
`debbfb1649c94be7ca1161c41439bc89b9b1e6d46e29d89caf1c8db871b3c4f1`.
The lightweight audit passed in 6.04+.06/22 s.

The standard repository checks also passed on the same working
tree with the other research notes still in progress.

```sh
python3 scripts/check_upstream.py
python3 -m unittest discover -s tests -v
python3 scripts/render_intervals.py --check
```

CPU times .03+.02, 7.10+.63 and .02+.01 s, each limited to
69 CPU seconds. All 64 tests passed, upstream was clean at
the pinned revision, render matched. The ledger, public figure
and project README are unchanged.
