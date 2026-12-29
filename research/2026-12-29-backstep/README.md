# Restarting a marked continued-fraction cover

29 December 2026 UTC. Initial version from
`0b625fc60ad8a61f70b95212ee6b1506af59470f`, pinned upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Local exploratory runs. **INCOMPLETE**. In particular covering every box
in one sample below would still leave all the other boxes to check.

[Height and marking data](../2026-12-28-run/README.md) ·
[preceding experiments](../2026-12-29-surgery/README.md) ·
[old policy](../2026-12-28-escape/README.md).

## Motivation

In the 11-rule trial 1,533 cells have 3,892 pending flags, of which
3,884 correspond to ordinary patterns.
If an ordinary hand would reach such a flag, one can also try a
different, possibly longer, pair of words at its **parent**.
When resetting the history in this way, read the actual new words
in the automaton which forbids all 11 patterns, including the post.
Reconnect at an old chart with only weak outstanding requirements.
The aim is to handle the whole preimage of the old hand.

The original chart may be a menu. To propose a different future one
can try the full ordinary state, even the digit excluded by that menu.
In addition one can move back a few digits on one or both arms and try
to diverge there. At a restart the new words must avoid any violation
crossing the new cut. Never rewind into the fixed entrance.

For example, on a single floating point instance (line 247 below,
lower ends of both shape ranges to within `2000/2^40`, the first
ratio midpoint and a target near the fifth recentering), both pasts
end in `1131213` from state 31. An alternative from the earlier pair
was `111/22`. It has fewer letters. Assigning extra weight 30 to
the second digit of any consecutive pair of 2s gives it greater total
weight. More generally use weight 31 for an edge with digit 2 from
one of the ordinary states 4,5,6,15,16,17,24 and 1 otherwise. Count
only the appended digits after the fixed entrance. The new pair must
increase total weight strictly. With unbounded growth of this weight
and comparable widths at restarts, both lengths tend to infinity.
One must still prove legal prefixes and a valid restart. Length or
weight growth does not by itself give that proof.

## Source and diagnostics

Python 3.12.2, GNU C++ 14.2.0, `-O3 -std=c++20`. The names here identify
disposable pilots, not a distributed checker. Local compilation caps
were 23 CPU seconds. For the input of the old hand tests use
[the original run](../2026-12-28-run/experiments.md). With `CACHE`
as in [the original replay](../2026-12-28-escape/README.md#7-再現)
the local commands had the form

```sh
w=work/backstep
r=work/run
t=$CACHE
args=("$t/chart" "$t/rows" "$t/bres" "$t/lowres" "$r"/bench/p{0,1,2,3,4,5,6} "$r/bench/c20")
tail -n +13212 "$r/bench/f0.log" | awk '/^uncovered/{print $2,$3,$5,$7,$8,$9,$10,$12}' > "$w/list"
TARGET="$w/list" RES=64 "$w/witness" "${args[@]}" < "$r/p1" > "$w/h64"
PYTHONPATH=research/2026-12-28-run:$r python3 -BS "$w/contexts.py" > "$w/dfa"
WITNESS="$w/h64" BACK=7 MAX=500 CAP=70000 SUB=4 DEG=21 TURNS=3 TRIM=1500 SOON=1 "$w/mass" "${args[@]}" < "$r/p1" > "$w/J"
```

Line numbers start at 1 in `list`. Of 2,551 first failures of a parental
test in the log, use 2,550 nonnegative rules. Keep the particular hand,
parent, rank, swap and enhancement. Run with shape resolution 64, depth
14, cutoff 4, *without* the old local protection. Output only the **first**
remaining box per hand, including duplicates, with source charts, parity,
ratio and both shape intervals in units of `2^-40` and remaining heights
in units of `2^-40/208`. The sample took 15.21 CPU seconds.
A stride-9 pilot took about 9 seconds. For lines 247–248 the older
local repair at these settings still gave these two boxes (15.70/70 s).

The 87-state graph was built by adding to each Hazel state the set
of unread forbidden continuations. For a coarse past interval start
with `[0,1]` at each state and take 24 rounds of incoming images
including the entrance values at 1 and 32.
The floating point `undo` looked for a terminal with no pending pattern
using midpoint parameters, excluding unconditional alarms and all
5,769 extra restrictions at cell level. At depth 0 of the rewind
3,145 of 3,151 history tests succeeded. Lines 1442,1443,1548,1549,2315,
2316 remained at depths 1–4 (108/120 passed at 4). For these six tests
all 588 and 9,330 history pairs passed at 5 and 6. Taking every fifth
box also passed at 4 and 5. The `room` variant required nominal margin
.00005. On the 510 boxes, depths 0,2,3,4,5 left 335,74,51,50,44 boxes
respectively. The last two tried 36,252 and 561,306 pairs.
On lines 239,241,247,1126,1442,2303, a 5 by 81 ratio and target grid
and near-lower shapes (offsets 58,23), depth 34,
rewinds 0,3,5,7, all samples passed at 5 and 7.
A typical call was

```sh
PLAN="$r/p1" CUTS="$r/bench/c20" EPS=.00005 "$w/room" "$t" "$w/dfa" 5 5 < "$w/b5"
```

The line-247 experiment above tested depths 0–7
(`ref` with `EPS=.00005 DEPTH=34`) and 3–7 (also `early` with
`EPS=.001 GAIN=30`, with and without lexicographic progress favoring
2 then 1 then 3). Depth 7 found the shorter alternative.
`quick` with this lexicographic order, `EPS=.001 GAIN=30` and
depths 3,5,6 on the eight distinct boxes remaining after G below
left 8,6,6 boxes. The depth 7 and 8 trials hit their local 28-second
limits after one line each and were not treated as failures.
The case-insensitive scratch volume reused `c` for run C, so the
graph was regenerated separately as `dfa`.

## Boxes, as opposed to point samples

For each represented history, put the proposed cylinders in the
coordinates of the parent. Use the projected *inner* interval of
each band, intersecting the masks over possible new bins. The trials
below use integer enclosures. They are development probes, still
restricted to first failures. The CPU figures in this table are
process `clock()` seconds (including repeated setup). Caps were
48 seconds except B and J at 52. The common order of parameters
is `BACK MAX CAP SUB DEG` for rewind, groups, visits, subdivision
and nominal depth. For the first trials require nonnegative net
lengths on each arm and a positive sum.

|ID|input|prototype|parameters|passed / sample|CPU|
|---|---|---|---|---:|---:|
|A|h64|pilot|5 110 9000 10 18|2313/2550|11.61|
|B|A pending|pilot|7 540 50000 13 18|10/237|14.56|
|C|A pending|pivot|0 35 19000 8 24|0/237|12.78|
|D|A pending|drift|0 35 26000 6 26|163/237|9.04|
|E|D pending|climb|0 12 20000 5 29|17/74|9.27|
|F|E pending|widths|0 12 24000 5 30|0/57|9.98|
|G|E pending|fine|0 12 24000 5 37|1/57|9.95|

C chooses a new common point when projecting each remaining piece.
D skips candidates whose inner hull misses the target and limits the
untranslated search to depth 14. E translates repeatedly (three
times), F adds partial menus and four translations, G uses five and
raises the internal raw grid from 54 to 59 bits, projection grid from
40 to 52 bits and arm length limit from 17 to 22.
`slices.py 239 240 241 247 1442` and `actual.py` tested necessary
opposite prefixes with midpoint or endpoint parameters. In line
247, near a long residual, `2113121123` did not give an opposite
prefix but `2113121122` did.

Using the weights above, `mass` restores 40 projected bits and
permits shorter replacements. `origin` adjusts the scale for long
pasts and checks a necessary ratio condition if one past is an
entrance. `uniq` and `unJ` are the distinct first boxes from G and
J still open, removing just the input index. In I,K,L,M,Qtest
the experiments restrict the shape on the 38 menu to the enclosure
from history 0, when present. This is for those **selected** cases,
not a restriction to impose in general.
Here `TRIM/SOON` caps visits per history node and sets the earliest
rewind length tried. `TURNS` counts translations. CPU caps are explicit.

|ID|input|prototype|parameters|TRIM/SOON, TURNS|passed / sample|CPU / cap|
|---|---|---|---|---|---:|---:|
|I|uniq|mass|8 4200 260000 5 22|1200/3, 3|6/8|8.85/48|
|J|h64|mass|7 500 70000 4 21|1500/1, 3|2497/2550|9.67/52|
|K|unJ|origin|10 6400 720000 4 24|1500/3, 3|3/4|8.90/35|
|L|unJ|origin|13 27000 2300000 7 23|2000/3, 3|3/4|9.13/42|
|M|unJ|credits|10 18000 1800000 6 22|1200/3, 3|40/64|9.87/45|
|N|uniq|fine|0 32 150000 7 44|–, 7|0/8|9.30/32|
|O|uniq|zoom|0 20 120000 5 30|–, 4|0/8|9.94/30|
|P|thick|fine|0 1 35000 0 26|–, 2|37/50|8.90/24|
|Qtest|unJ|origin|0 700 220000 15 24|–, 2|4/4|8.79/26|

M gives +32 to edges ending at 16 and independently tests extra
weights for 15 or 17, 30 or 31, 17–29, and 1 (all 16 choices).
O tries to normalize a residual within a smaller prospective pair
after the third translation (zero-based `ZSTART=2`, `ZMAX=4`).
P and Qtest start the first translation at total length 18 instead
of 14. For P keep the lower corner of 247, reduce the ratio length
87,468,028 by powers 0–9 of two, and reduce the two shape lengths
85,700,106 and 15,530,833 simultaneously by powers 0–4 (integer
floors). This showed the importance of subdivision of the ratio.

Additional diagnostics on 247 used the lower shape endpoints
`294339616653/2^40` and ratio numerator 969188760901.
`eval247.py` sampled possible ordinary terminal bands along a
shifted path. `bare.py` used a 106-bit grid, offsets 416000–430500
by 500 in units `2^-52/208` relative to the fifth point of G
`(225246208579936738,323716952157240338)/2^59`, depth 66
(.09/5 s). `plunge.py` had a normalization error in its first run,
then hit a 9 s limit. With 178 bits and a 3,200-node cap
(.71/9 s) depths 21,30 left no raw gap and 40,48,56,70,88
hit the cap. A breadth-first test `bfs.py` and a version `bfsx.py`
removing compulsory cells and cuts reached an old row by depth
20 (.28/12 s and .29/6 s). Taking 241 ratio samples including both
ends gave maximal depth 22, also at three paired shape samples on
91 ratios. With the lower shapes and 1,600 left grid points, depth
limit 62 and cap 4,000, the sampled depths were 20,21,22 with
counts 45,90,1465 (1.77/8 s). The probes use discrete parameters,
a mixture of rounded ratios and integer endpoints, and optimistic
bands. These counts were used only to tune the next search.

## Full preimages on selected flags

The input `failF0` was filtered to **nonnegative** rules.
It contains 3,884 flags on **1,532** of the pending cells. A comparison
to the original log found an additional unconditional deletion and
seven history exclusions. They must also be covered. Test all
seven variants of rules 6 and 9 (0-based indices 5 and 8), just
variant 0 for the others. The resulting 18,020 jobs omit the eight
extra tests. A trial with `STEP=97` starts at line 1 in this filtered
file and takes 203 jobs. Use the shape grid 16, original search
depth 12, cutoff 4. The previous local repair was off.

```sh
TARGET="$r/failF0" BACK=8 MAX=1000 CAP=105000 SUB=13 DEG=24 MID=18 TURNS=2 \
  SPEED=6400 EARLY=20000 LAST=9000 LATE=1 TRIM=900 SOON=2 STEP=97 \
  "$w/combo" "${args[@]}" < "$r/p1" > "$w/probe3"
```

* `probe1` used `splice`, parameters `8 1000 52000 3 23`,
  `MID=14 TURNS=3 TRIM=800 SOON=2 SPEED=4700 MODE=1`.
  Passed 189/203 (21.27/80 s). 12 of the remaining jobs
  first failed via 1344549.
* `probe2` used `splice` and `0 410 80000 15 24`,
  `MID=18 TURNS=2 SPEED=4800 MODE=1`.
  Passed 165/203 (37.43/85 s). Two job failures in common with
  probe1, but their first failed parental hands differed.
* `probe3` as above gives a choice of rewind and subdivision
  within each box. Passed 201/203 (17.29/66 s). `SPEED` is
  a cheaper limit before the finest grid. `EARLY,LAST` cap
  two attempts using pasts. `LATE` is subdivision after unwinding.
  The first build of `splice` used out-of-scope diagnostic names.
  Both were replaced with the current chart indices.


Removing `STEP=97` in the last command gave `sweep3`,
17,377 of 18,020 through (891.32 + 5.51 CPU seconds, cap 1,180).
This initial development run left 643 jobs, comprising 244,52,22,44,18,
2,164 of the seven history variants in order, and 97 other jobs.
By rule index 1,2,5,6,7,8,9,10 the counts were 4,6,262,6,2,284,4,75.
There were 133 distinct pairs of first failing parent and reported
box, including a separate class for missing diagnostics at a budget.
These representatives are neither disjoint nor sufficient for a
complete check of the remaining jobs.

Restoring the eight missing negative rules gives 651 jobs on
399 lines and 212 cells for the next check. The question is whether
finer past intervals and a combination of restarting with ordinary
local protection can handle them all. A full replay must use the
[unfiltered list](../2026-12-29-restart/pending.txt), check its
correspondence to the original output and recheck every job.
See [the argument](../2026-12-29-restart/argument.md) for the
additional obligations. The probes on this page are not part of
the certificate.
