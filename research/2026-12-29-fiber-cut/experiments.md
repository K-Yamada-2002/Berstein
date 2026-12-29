
# Tests of unstable heights

29 December 2026 UTC, starting from Berstein
`4e3d4fbc1a8c6598dbc841f9c222935da709b646`. Upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The five extra cells used in the first binary test and the
larger set in the `131` test come from the working list of
[265 reservations](../2026-12-29-reserved/cells.txt).
The closed table is the one covered by [independent replay](../2026-12-25-revisable/independent-2026-12-25/README.md).
Each experiment ran as one local process. Times are user +
system CPU seconds / limit. For GNU 14 use the local SDK 13.3
[wrapper](../2026-12-29-trim/experiments.md). Exploratory programs
in `work` are outside the proof.

## From tests of cover to tests of failure

One early diagnostic in `work/persistence` set `bits=1`,
`gain[1]=Z*Z`, all later gains and the bridges at each step to
zero, and repeatedly called `combine` on every row of the
[mesh](../2026-12-28-mesh/combine.hpp). The input was
`python3 -BS research/2026-12-28-mesh/geometry.py one 24 2 3 12 28 20000000000001`,
.13+.01/8. A direct GNU 14 build failed with the SDK selection
.24+.16/12. The wrapper built the C++17 test at `-O3` in
.89+.27/12. In 15,552 rows with up to 12 intervals the nominal
relative mass at steps 10 and 20 was .897117 and .0852439,
mean maximum width .562137 and .0165257. CPU stop 19.90+.13/20,
exit 152. The intended 60-step trial is **unknown**.

Instead, on the unguarded 34-state chart, test what must happen
if a height is missing. Use `CACHE` for the directory containing
`chart,rows,bres,lowres` and `PLAN` for the file of 2,512,758
alarms with headers. The [receipt](verification.json) gives all
five hashes. State and edge bounds come from `Chart` in
[the run test](../2026-12-29-twos/constants.py).

In `work/fiber-cut` the floating-point pilot `prep.py` +
`pilot.cpp` used the true vertex graph but maximized each
child separately across a whole parent tile, with ratio cutoff
.01 and endpoint slack `1e-6`. Command `pilot "$CACHE/rows" k w s n`,
where $k$ is ratio stride, $w$ is maximum tile width, $s$ the
exponent and $n$ the limit. Prepared .11+.02/5, built
.61+.36/10. At `18 26 .58 32` it reached .999844 at step 26
(494,848 tiles, 1,764,909 parts, .69+.04/12). At
`12 13 .4 38` and `8 8 .34 42` it still had 1.02293 and
1.02923 at the limits (1.22+.05/9, 2.09+.06/9).
Only diagnostic.

## Exact variants

All subsequent test builds here used C++17 `-O3 -Wall -Wextra`.
The table below lists the input to `inputs.py` after `CACHE`,
including number of bins below the table, with step limit last.
A failed inequality gives no dimension lower bound.

* A first version projected each child back to parent unit height
  intervals as in [binary.cpp](binary.cpp), and maximized the sum
  there. Build .73+.36/14. `3/8 13 8 13 55` .20+.03/4 for
  constants and 4.83+.10/22, success at 47. `3/10 11 6 15 64`
  .20+.03/4 and 7.24+.13/18, no success.
  Checking all extreme bins for entry at 0 or 208 took .33+.06/3,
  neither occurred. With extra peak logging (.59+.27/14)
  `3/10 9 6 15 40` .18+.02/4 and 5.44+.08/16, no success.
* Then used the simultaneous half-planes of [cut.cpp](cut.cpp).
  GNU build 1.30+.29/14 warned about potential recursion past
  3 entries, though the input has at most 3 digits. Added a
  separate runtime limit and skipped the empty term, build
  .92+.17/14. The last pilot variant made the split on the
  narrower side an alternative when every result would still
  be above the minimum width ratio. Build 1.50+.33/14.

|Method|Parameters|Constants|Test|Result|
|---|---|---:|---:|---|
|half-planes|`3/10 13 8 13 65`|.19+.04/4|2.41+.06/22|no|
|half-planes|`3/10 6 6 16 72`|.22+.03/4|4.97+.14/20|70|
|omit empty|`6/25 4 8 13 67`|.20+.03/4|5.16+.12/20|no|
|both orders|`6/25 8 7 13 70`|.19+.03/4|6.99+.11/20|no|
|common geometry, build .98+.29/14|`27/100 4 6 14 78`|.21+.02/4|6.30+.10/20|no|

For `131`-free arms use the suffixes reachable from 16 with
`22` in the past. This gives 24 pairs of ordinary state and
suffix, with distinct ordinary states (.10+.04/3). Initially use
all of the **unrestricted** Hazel guarantee.
The pilot `sub.py` has arguments `HERE CACHE k w s`.
It uses 13 bins below the table. At `8 6 1/5`, `3 5 6/25`,
`2 4 6/25`, constants .17+.04, .18+.04, .17+.03 each /4,
limits 70,70,93, no success (1.80+.06, 4.20+.12, 7.92+.11
each /15). Retried the last with 180 steps, success at 118,
8.72+.09/21.

In the common-geometry 34-state test at `27/100`, 30 two-sided
pruning rounds kept 401,072 of 3,556,130 vertices, 29,561
with a simultaneous branching term. Build 1.24+.34/13 and
3.53+.08/14. This motivated pruning **before** subdividing.
Compilation 1.05+.26/14. Set `6/25 6 8 15 94`, then 14
pruning steps followed by stride 2, width 5, then 12 steps
followed by stride 1, width 4. At 94 still above threshold,
.18+.02/4 and 24.72+.22/26. Precompute the compatible
ratio bins once for each state, digit and parent bin. Build
1.18+.13/14. At `6/25 8 7 15 130` use 14 steps and 2,4,
then 12 steps and 1,2. Success at step 113. Preparation .18+.02/4,
test 5.83+.14/20.

For the restricted graph inspect the smallest cost over all
reachable vertices of a given ordinary state under `131` avoidance.
One diagnostic .57+.03/3. The 11-rule version keeps cost at
least 5, unlike window. The pilot generated the sorted list
of 2,656 cells from the original and proposed restrictions,
all reservations and the unconditional alarms (2.18+.04/9).
The finite start check from **all** vertices stabilized after
9 further digits for eleven, 6 for pair and 11 for window
(.55+.03/5). Compilation 1.43+.32/14. With stride 8, width 6,
13 small bins, then the same two stages as for Hazel, `6/25`
succeeded at 64 (generation .17+.03 and .01+.01/5, test
1.83+.14/21 with 143 steps). Changed the last width to 1
for `1/5` and reached 104 (generation .17+.05 and .01+.01/5,
test 2.05+.14/12 with 130 steps).

One more test omitted the `131` restriction on the contact arms.
Cost statistics for the 34 ordinary states .55+.04/3, all
4,462 exclusions 2.12+.05/9. A first generator had a quoting
error and compilation lacked the source (.01+.03/14).
Corrected build 1.07+.23/14. At `3/10 10 10 12 115`, with the
same two refinements as the final Hazel check, the **pilot
storage bound** of 20 million terms stopped the first refinement
(generation .17+.02 and .01+.00/5, test 4.30+.24/25).
No conclusion for the full guarded graph.

## Binary runs and alternating pairs

On the induced graph of the 10 binary states, first kept the
budget unrestricted. `bp.py` supplied `HERE CACHE k w` and
one interval below the chart. The test simply retained all
vertices with an edge to a surviving vertex. Build .76+.36/14,
`9 4` .11+.02/4 and .20+.04/14 with 10,576 at step 20.
`2 1` .12+.02/4 and .94+.04/14 with 21,982 at step 20.
Reading the 3 alternative graph state sets 1.53+.05/3,
costs and transitions 1.41+.06/4. The scan of ranks and marked
rows for the binary states took 4.55+.11/9. A conservative
guarded version at stride 2, width 1 also removed the reserved
cells, all selected cells and promotions from rank 6 in a pair
involving 15, 18 or 21. Build .63+.27/14 and test
1.13+.07/16 with 22,479 at step 26. Dumping the surviving edges
(build .70+.28/14, test 1.23+.10/16), then decomposing by two
graph traversals (.09+.02/5, repeated .09+.02/4), gave 12
cyclic components. Ten used the extra bin below the table,
which a balanced binary path never needs. The other two
contained only 5 and 7. No proof uses this decomposition.

Projection-specific probes near the alternating pair were
floating-point only. The first two levels of departures from the
alternating branch (.03+.02/4) prompted `cone.py` at depths 3
through 6 (.07+.01/4, then .07+.01/4 after correcting which
pair of negative endpoints to divide by). For the scaled offsets,
`cusps.py` initially missed an import (.01+.01/5), a first
outer test at depths 4,5 left the whole common cylinder in play
(.15+.02/4), and separating its first two scales still gave no
gap by that coarse test (.86+.02/5).
In `rings.py` take all pairs of alternating-prefix lengths below
6 with one below 2. Reduce covered offset magnitudes modulo
the period scale. For slopes `k/1000+.000001`, `400<=k<580`,
63 left some positive offsets open (.22+.05/5, after a
.04+.02/3 inspection). At relative positions .005, .25, .5,
.75 and .995 in those intervals, `contact.py` tried ordinary
table entrances along all digits ordered by larger width,
with up to 15 digits and 5 scales. 2 of 605 left open,
.34+.08/6. On the finer grid `4000<=k<5800` with denominator
10,000, 30 digits and 7 scales left 26 of 5,970, .56+.06/8.
`gaps.py` (initial recursive import .17+.04/4, corrected
.31+.06/4) tested hulls through 26 digits excluding a common
initial `12` on both sides. At (.495,.398) and (.538,.393)
it found separation for the first three levels of offsets
and from zero. On the opposite side the initial bin probes ran
.20+.04/4 and .31+.03/3. Passing to rational bounds, the two
boxes of gaps and the one-sided test took .73+.06/8.
Inspection of the latter at .22+.04/5 and .04+.02/3 allowed
simplification to two fixed bands.

The 10-step core and the period edges for each graph were checked
in .56+.04/5. A direct comparison on binary rows found five
additional reserved cells. The first lookup used the wrong folder
for `holes.txt` and was retried using the 2026-12-28 run.
Changing to **both** past and future pruning and dropping the low
bin, the common binary checker pilot built in .66+.32/12,
and completed in .60+.07/12. An initial Python preflight checked
the older deletion list before including automatic alarms and
stopped (.15+.05/10). Checking it after including those alarms
matched the binary input bytes, 2.33+.04/10.

## Completed replays

In addition to the input checks, both replays compute the graphs
and all weights. Each command uses the previously generated ranks
and alarm list with hashes checked. All other experiments above
are exploratory.

```sh
d=research/2026-12-29-fiber-cut
(ulimit -t 43; time env CXX=work/escape/cxx python3 -BS "$d/verify.py" \
    --cached-ranks "$CACHE" --alarms "$PLAN" > work/fiber-cut/v.json)
cmp work/fiber-cut/v.json "$d/verification.json"
(ulimit -t 81; time env CXX=clang++ python3 -BS "$d/verify.py" \
    --cached-ranks "$CACHE" --alarms "$PLAN" --sanitize --check)
```

GNU 14 emitted the [receipt](verification.json), 12.54+.84/43.
Clang with UBSan matched at 23.67+.59/81. Each exited 0.
No Lean proof was made. Next question for this estimate is whether
one can remove the `131` restriction in the 11-rule cut by treating
small allowances separately according to the actual histories.
