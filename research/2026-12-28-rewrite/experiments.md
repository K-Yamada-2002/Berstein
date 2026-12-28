# Discovery and verification log

2026-12-28 JST. Berstein `ad6ea257f4299a2ea3336c61b452e50c2903ddca`,
read-only upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The ordinary table and the two polytope routines are from
[the preceding projective experiment](../2026-12-28-projective/README.md).
All exploratory programs named below are scratch derivatives in
`work/hinge`, excluded from the proof. One process per search,
local CPU only. The retained data can be replayed without reproducing
the floating discovery, temporary scans or heuristic priorities.

## Revisable search

The initial model `one1` has four labels, forbids `131` and remembers
the final digit. `mid1` is the ten-label model of the new certificate.
The numerical probes used C++20 and GCC 14.2 with `-O3`.
Arguments after a chart are half the number of ratio bins, maximum
absolute log ratio, height grid size, length limit, iteration limit,
the initial mask parameter, output and optional seed. Default
iteration is simultaneous deletion. A work or fragment limit leaves
the job **unresolved**.

1. With fixed endings the initial `tally` scan of 1,344 rows
   flagged 24,732 units, including 8,499 at initialization and
   16,233 in propagation over 1,108 rows. Testing centroids of
   failed pieces for impossible past shapes used
   `DISPLAY=1500 BY=17 WORK=8000 BULK=1 CAP=2000 SPLIT=3`,
   `scope one1.in 72 1.88 1920 11 1 .7 tmp skd`, and a second
   sample on `ce11`. With the correct signs and interval traversal,
   296 and 171 of the respective 1,500 samples were excluded through
   depth seven, with additional exclusions
   `159,85,37,14,1,0,0,0` and `117,35,9,6,4,0,0,0`.
   A second interval lookup agreed. Discarded an earlier incorrect
   traversal and all counts from it. At depths 11,13,15,17,
   `far` with stride 173, work 22,000, cap 3,000, split 3, bulk 1,
   same `skd` grid, still marked 271,263,259,256 units on 40 rows
   with 38 rows affected each time.
2. `stripes` with 5 lines, mode 3 on `one1 42 1.82 312 7 220 .70`
   reached fraction 0.908435 with one change still pending.
   `lean` here was a numerical search name, unrelated to Lean.
   On that seed with 5 lines, work 5,400, cap 1,400, trial 0,
   bulk 1, 14 rounds, about 622,000 of 1,904,662 units remained
   with 555 limits. `slit` with 11 lines on `42 1.82 384 7 9 .7`
   at work 4,000, cap 1,200 had 480 limits and 56,277 new marks.
   With 13 lines, work 3,500, cap 1,400 and `56 1.86 1280 9 6 .7`
   from the inverted doubled `c56` seed, 966 limits.
3. The initial `peel` run at `32 1.80 256 7 30 .5`, work 8,800,
   cap 2,000, axis 6, factor 1.035, trial 0, bulk 1, suggested
   closure after 17 rounds. **Rejected.** The exact check failed
   on row 0. The future-language alias `TWIN=1` could treat
   state `2` as `3`. These have different last digits. The inverse
   move is then unjustified. With `TWIN=0`, 783 of 1,024 rows
   still failed on that mask. All retained revisable data use
   actual states. None of the earlier alias results is used.
4. With `TWIN=0 TRIM=2e-6 PAD=1e-9 FAC=1.035 TRIAL=0 BULK=1`,
   `peeltrim` on `one1 32 1.80 256 7 24 .5`, axis 6, work 5,800,
   cap 1,800, 60 CPU seconds, completed 14 rounds with 535 limits.
   `one2 30 1.84 208 7 22 .5` at work 2,100, cap 1,200, 65 seconds,
   completed 11 rounds with 2,577 limits.
   `ancestry` with recall 2, extra length 6, work 3,500, cap 1,800,
   axis 6 and `one1 32 1.80 256 7 16 .5` ended with 453 limits and
   298 changes. Recall 3, work 11,000, cap 1,600, axis 7,
   `24 1.82 140 7 17 .5` completed 10 rounds by 56 seconds,
   270 limits and 6,998 changes. Recall 2, work 5,300, cap 1,800,
   axis 7, `54 1.9 1024 8 26 .5` completed 17 rounds by 74 seconds
   with 673 limits and 80 changes.
5. In single-round `slide` probes on a partial `pt6` snapshot
   (stride 31, trial 1, work 65,000, cap 2,500, axis 8, extra 7),
   recall ranged from 2 to 4, permitted shortening was 0,1,2,2,3
   and tie order was 0,0,123,123,231. The individual recall
   assignments were not retained. Counts of marked units
   were 230,263,252,199,150, with 3,1,1,2,4 limits. These are
   diagnostic counts only. On `skd`, `slideg` with trial 1, real 0,
   split 3, factor 1.01, stride 97, work 30,000, cap 3,000, axis 8,
   extra 7 and recall 1 through 3 gave 291,199,155 with 1,2,3 limits.
   On `c56` with `56 1.86 640 8 1`, stride 17, factor 1.035,
   work 25,000 and cap 2,000, the corresponding `slide` probes
   marked 359,276,260 with no limits. No lower model closed.
6. `stack` mode 2, axis 6 for `cp1,cu1,hi1` at
   `31 1.79 104 7 180 .7` gave fractions 0.908218,0.852729,0.884507.
   On `cp1`, `inflate` with pad 0.00001, trial 0, work 1,600,
   bulk 1 and cap 1,100 left 637 limits at round 8.
   `peeltrim` at `cp1 32 1.69 216 7 18` with work 2,200,
   cap 1,200, axis 6 had 244 limits. On `mid1 10 1.49 40 6 17`
   with trim 0.00003, pad 0.0000001, work 2,250, cap 800,
   axis 5, 74 limits remained.

The actual successful proposal used this change of settings from
the last test. These commands document discovery only.

```sh
h=work/hinge
export TWIN=0 TRIM=1e-5 PAD=1e-7 FAC=1.035 TRIAL=0 BULK=1 AXIS=6
WORK=2800 CAP=1300 "$h/peeltrim" "$h/mid1.in" 20 1.6 112 7 35 .5 "$h/mp1"
WORK=24000 CAP=2400 "$h/peeltrim" "$h/mid1.in" 20 1.6 112 7 18 .5 "$h/mp2" "$h/mp1"
TRIAL=1 WORK=24000 CAP=2400 "$h/trimguide" "$h/mid1.in" 20 1.6 112 7 1 .5 "$h/mp2h" "$h/mp2"
```

The first run reached round 23 with four limits. The second had
no remaining changes or limits at round 2. The chart inputs are
from the one-symbol shape convention in
[chart.py](../2026-12-20-width/chart.py). With shape midpoint $r$
and approximate tail endpoints $m,M$, put $s=(1+rM)/(M-m)$.
The chart is $(1.00001(s-r/2),1.00001(-ms-1/2),r,1)$ rounded on
grid $2^{-40}$. The ratio cuts are rounded values of
$1/(1+\exp(1.6j/20))$, $j=20,\ldots,0$. Only the resulting
integers are used in the proof. The exact check uses a smaller
parent expansion $10^{-10}$ and **all** predecessor pairs.
The alternative halfspace check ran to completion, 47,582 cells,
433,671 calls considering both branch orders, peak 112 residual
pieces, about 513 CPU seconds locally.

## Discovering the exact bound

For the revisable table, `rroute.py 4.1 4.50985` starts with all
unordered pairs of digits and retains the entry with greatest upper
endpoint over each frontier. Use total length at most 32, test
bands when hull lengths have ratio within 14, allow extension of
either side down to a ratio of 1/9 of the other, enforce legality
and check the cost of the immutable heads against the rational
just below $6\sqrt{1495}/53$. The discovery used lower-end slack
$10^{-10}$ and rounded the next frontier down on a $10^{-13}$ grid
with one further unit of slack. A longer run passed 461 entries
near 4.5098503607445 and stopped by 20 seconds without bridging
the next interval. Only the first 458 entries are retained.

The simpler fixed-prefix route was found **after** the proof using
rewrites. Enumerating all pairs through individual depths 2,3,4,5
reached 4.1, 4.23053, 4.37357, 4.45759 respectively at the same
cost threshold. An earlier scratch loop comparing against the last
selected interval instead of the old frontier hit the 25-second
limit and was corrected. `fixedbase.py 4.1 4.50985 4.377195833022159575 22 direct`
used the greedy rule below with all unordered initial digit pairs,
legal words and slack $10^{-9}$. The result has just 74 entries.

Above 4.50985, `maxlong.py left right cap depth tag` uses both orders
from `12/13`, tests bands within a factor 12 and offers either
extension down to a factor 1/11, dropping a branch when a lower
competitor already reaches the cap. Here allow arbitrary fixed
heads, then the earlier three-ban continuation graph. Choose the
largest endpoint over entries with strict lower slack $10^{-60}$
at the old frontier and verified upper competitor below the proposed
cap. Logs rounded to 48 decimal places for finding probes. The
actual advancing endpoints are rational and unrounded.

* The trials `4.519446 4.52 4.427933 78`,
  `4.51944885 4.52 4.42794352 54`,
  `4.519448969992 4.5194489700 4.427943517499 84`
  stopped after 192,85,62 entries. Their lines 63–77, 53–65,
  21–24 after removing 8,4,4 threes respectively gave the repeated
  templates of `shell0,1,2`. Both reaches are proved with four
  threes as the starting length, including the first template
  originally found with eight.
* A five-stage scan of the direct intervals in the
  [coverage table](README.md#coverage), with the two parts of
  Line 2 initially united, used depth 72 and successively tighter
  caps. At 4.427943517497810 the entry counts were 66,52,44,52,63.
  At 4.4279435174978094 they were 66,52,53,52,63. A finite outer
  scan to radius 32 eliminated a subinterval for the cap ending
  in 8093. The split region was located by testing offsets
  $10^{-19}$ through $10^{-25}$ from the failed frontier, then
  directly checking the whole rational interval in `lower.py`.
* Near the obstruction the two long 1-runs suggest the exact
  $t_*,c_*$. With cap `4.42794351749780933048781183731043694645`,
  `4.519448969992 4.51944896999223530000` at depth 88 stopped
  after 22 lines. Line 14 stripped of six 1s gives `onesL`.
  Starting instead at `4.5194489699922352993522648` up to
  `4.5194489699961314` at depth 102 gave 123 entries. Lines
  81 down to 73 stripped of six 1s give `onesR`. The exact uniform
  windows at even starting lengths 6,8,10,12 all overlap across
  scales. The proof uses 6. Retain the first 13 lines of the
  left trial and 43 lines found starting on the right at
  `4.519448969992235303` with depth 72. Both sides overlap the
  uniform windows. The other four chains are unchanged from
  the 8094 trial.

All direct and annular lower joins are strict. All caps are checked
without trusting search output. On the final data `replay.py --minimum`
passed in about 8 CPU seconds and `replay.py` in about 90.
The exact results are recorded in [entries.json](entries.json).
The replay snapshot uses string keys for the three families of
3-insertions and a list for the two ancillary bounds, so that JSON
round trips exactly.

The next question concerning the conjecture is whether
$m(t)\le t$ for $4.1\le t<4.311782117799628312$. At the lower end
the language used by the positive certificate permits competitors
far above the target. Searching for a returning family with the
single ban `131` is an intermediate test. Neither the interrupted
runs nor the failed masks give any mathematical exclusion there.
